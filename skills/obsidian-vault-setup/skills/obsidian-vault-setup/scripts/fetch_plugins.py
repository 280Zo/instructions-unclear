#!/usr/bin/env python3
"""Download Obsidian plugins from their GitHub releases and verify every file
against the SHA-256 digest GitHub publishes for it.

  plan    --manifest M                     list each plugin's latest release (downloads nothing)
  fetch   --manifest M --out DIR --expect ID=TAG ... [--allow-no-digest ID ...]
                                           download exactly the approved tags into a new folder
  install --from DIR --vault V             move the verified files into V/.obsidian/plugins/

Exit codes: 0 ok, 1 a plugin failed (the message names it), 2 usage.
Standard library only.
"""

import argparse
import hashlib
import http.client
import json
import re
import shutil
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ALLOWED_HOSTS = {"api.github.com", "github.com", "objects.githubusercontent.com",
                 "release-assets.githubusercontent.com"}
MAX_BYTES = 20 * 1024 * 1024
TIMEOUT = 30
REQUIRED = ("main.js", "manifest.json")
OPTIONAL = ("styles.css",)
ID_RE = re.compile(r"^[a-z0-9-]+$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
TAG_RE = re.compile(r"^[A-Za-z0-9_.+-]+$")
HEX_RE = re.compile(r"^[0-9a-f]{64}$")


class SetupError(Exception):
    pass


@dataclass
class Plugin:
    id: str
    repo: str


@dataclass
class Manifest:
    min_obsidian: tuple[int, int, int]
    plugins: list[Plugin]
    # (plugin id, tag, file) -> sha256 hex, for releases GitHub publishes no digest for
    known: dict[tuple[str, str, str], str] = field(default_factory=dict)


@dataclass
class Asset:
    name: str
    url: str
    digest: str | None


@dataclass
class Release:
    tag: str
    assets: dict[str, Asset]


def _version(text: str) -> tuple[int, ...]:
    return tuple(int(p) for p in re.findall(r"\d+", text)[:3])


def parse_manifest(path: Path) -> Manifest:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    minimum = None
    plugins: list[Plugin] = []
    known: dict[tuple[str, str, str], str] = {}
    section = ""
    for line in lines:
        m = re.match(r"^Minimum Obsidian version:\s*(\d+\.\d+\.\d+)\s*$", line)
        if m:
            minimum = _version(m.group(1))
        if line.startswith("## "):
            section = line.strip()
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Plugin id" or set(cells[0]) <= {"-", ":"}:
            continue
        if section == "## Plugins" and len(cells) == 2:
            pid, repo = cells
            if not ID_RE.match(pid) or not REPO_RE.match(repo):
                raise SetupError(f"manifest: bad plugin row {pid!r} {repo!r}")
            if any(p.id == pid for p in plugins):
                raise SetupError(f"manifest: plugin {pid!r} is listed twice")
            plugins.append(Plugin(pid, repo))
        elif section == "## Known hashes" and len(cells) == 4:
            pid, tag, name, digest = cells
            digest = digest.lower()
            if (not ID_RE.match(pid) or not TAG_RE.match(tag) or name not in REQUIRED + OPTIONAL
                    or not HEX_RE.match(digest)):
                raise SetupError(f"manifest: bad known hash row {cells!r}")
            known[(pid, tag, name)] = digest
    if minimum is None:
        raise SetupError("manifest: no 'Minimum Obsidian version: X.Y.Z' line")
    if not plugins:
        raise SetupError("manifest: no plugins under '## Plugins'")
    return Manifest(minimum, plugins, known)


def allowed_url(url: str) -> bool:
    parts = urllib.parse.urlsplit(url)
    return parts.scheme == "https" and parts.hostname in ALLOWED_HOSTS


def _read(opener, url: str, pid: str) -> bytes:
    if not allowed_url(url):
        raise SetupError(f"{pid}: refusing to fetch {url}")
    try:
        with opener.open(url, timeout=TIMEOUT) as resp:
            if not allowed_url(resp.geturl()):
                raise SetupError(f"{pid}: redirected to {resp.geturl()}")
            data = resp.read(MAX_BYTES + 1)
    except SetupError as exc:
        raise SetupError(f"{pid}: {exc}") if not str(exc).startswith(f"{pid}:") else exc
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as exc:
        raise SetupError(f"{pid}: download failed for {url}: {exc}") from None
    if len(data) > MAX_BYTES:
        raise SetupError(f"{pid}: {url} is larger than {MAX_BYTES} bytes")
    return data


def lookup_release(repo: str, tag: str | None, opener, pid: str = "") -> Release:
    if tag is not None and not TAG_RE.match(tag):
        raise SetupError(f"{pid}: bad tag {tag!r}")
    url = f"https://api.github.com/repos/{repo}/releases/" + ("latest" if tag is None else f"tags/{tag}")
    try:
        data = json.loads(_read(opener, url, pid or repo))
        if not isinstance(data, dict):
            raise TypeError("release data isn't an object")
        assets = {a["name"]: Asset(a["name"], a["browser_download_url"], a.get("digest"))
                  for a in data.get("assets", [])}
        return Release(str(data["tag_name"]), assets)
    except (KeyError, TypeError, AttributeError, ValueError) as exc:
        raise SetupError(f"{pid or repo}: unexpected release data: {exc!r}") from None


def plan(manifest: Manifest, opener) -> list[tuple[str, str, str, str, str]]:
    rows = []
    for p in manifest.plugins:
        rel = lookup_release(p.repo, None, opener, p.id)
        for name in REQUIRED + OPTIONAL:
            if name in rel.assets:
                status = rel.assets[name].digest or (
                    "known hash" if (p.id, rel.tag, name) in manifest.known else "no digest")
                rows.append((p.id, p.repo, rel.tag, name, status))
            elif name in REQUIRED:
                rows.append((p.id, p.repo, rel.tag, name, "missing"))
    return rows


def _fetch_one(p: Plugin, tag: str, dest: Path, allow_no_digest: set[str], minimum, known, opener):
    rel = lookup_release(p.repo, tag, opener, p.id)
    if rel.tag != tag:
        raise SetupError(f"{p.id}: release is {rel.tag!r}, but {tag!r} was approved")
    for name in REQUIRED:
        if name not in rel.assets:
            raise SetupError(f"{p.id}: release {tag} has no {name}")
    dest.mkdir()
    rows = []
    for name in REQUIRED + OPTIONAL:
        asset = rel.assets.get(name)
        if asset is None:
            continue
        expected_known = known.get((p.id, tag, name))
        if not asset.digest and not expected_known and p.id not in allow_no_digest:
            raise SetupError(f"{p.id}: GitHub publishes no digest for {name} and the manifest has no "
                             f"known hash for {tag}")
        data = _read(opener, asset.url, p.id)
        got = hashlib.sha256(data).hexdigest()
        if asset.digest and asset.digest.lower() != f"sha256:{got}":
            raise SetupError(f"{p.id}: {name} doesn't match GitHub's digest ({asset.digest}, got sha256:{got})")
        if expected_known and expected_known != got:
            raise SetupError(f"{p.id}: {name} doesn't match the manifest's known hash ({expected_known}, "
                             f"got {got})")
        (dest / name).write_bytes(data)
        rows.append((p.id, tag, name, got))
    try:
        mf = json.loads((dest / "manifest.json").read_text(encoding="utf-8"))
    except ValueError as exc:
        raise SetupError(f"{p.id}: manifest.json isn't valid JSON: {exc}") from None
    if not isinstance(mf, dict):
        raise SetupError(f"{p.id}: manifest.json isn't a JSON object")
    if mf.get("id") != p.id:
        raise SetupError(f"{p.id}: manifest id is {mf.get('id')!r}")
    if _version(str(mf.get("minAppVersion", "0"))) > minimum:
        raise SetupError(f"{p.id}: needs Obsidian {mf.get('minAppVersion')}, newer than "
                         f"{'.'.join(map(str, minimum))}")
    return rows


def fetch(manifest: Manifest, expect: dict[str, str], out: Path, allow_no_digest: set[str],
          opener) -> list[tuple[str, str, str, str]]:
    out = Path(out)
    ids = {p.id for p in manifest.plugins}
    if set(expect) != ids:
        raise SetupError(f"approved tags must cover exactly these plugins: {', '.join(sorted(ids))}")
    if out.exists():
        raise SetupError(f"{out} already exists")
    if not out.parent.is_dir():
        raise SetupError(f"{out.parent} isn't a folder")
    tmp = Path(tempfile.mkdtemp(prefix=f"{out.name}.partial-", dir=out.parent))
    try:
        rows = []
        for p in manifest.plugins:
            rows += _fetch_one(p, expect[p.id], tmp / p.id, allow_no_digest, manifest.min_obsidian,
                               manifest.known, opener)
        tmp.rename(out)
        return rows
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise


def install(staging: Path, vault: Path) -> None:
    staging, vault = Path(staging), Path(vault)
    plugins = sorted(d for d in staging.iterdir() if d.is_dir())
    for d in plugins:
        target = vault / ".obsidian/plugins" / d.name
        clash = [f.name for f in d.iterdir() if (target / f.name).exists()]
        if clash:
            raise SetupError(f"{d.name}: {', '.join(clash)} already in {target}")
    for d in plugins:
        target = vault / ".obsidian/plugins" / d.name
        target.mkdir(parents=True, exist_ok=True)
        for f in d.iterdir():
            shutil.move(str(f), str(target / f.name))
        d.rmdir()
    staging.rmdir()


class _Redirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not allowed_url(newurl):
            raise SetupError(f"redirect to {newurl} refused")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def make_opener():
    opener = urllib.request.build_opener(_Redirects())
    opener.addheaders = [("Accept", "application/vnd.github+json"),
                         ("User-Agent", "obsidian-vault-setup")]
    return opener


def _print(rows):
    for r in rows:
        print("\t".join(r))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_plan = sub.add_parser("plan")
    p_plan.add_argument("--manifest", required=True, type=Path)
    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("--manifest", required=True, type=Path)
    p_fetch.add_argument("--out", required=True, type=Path)
    p_fetch.add_argument("--expect", nargs="+", required=True, metavar="ID=TAG")
    p_fetch.add_argument("--allow-no-digest", nargs="*", default=[], metavar="ID")
    p_inst = sub.add_parser("install")
    p_inst.add_argument("--from", dest="staging", required=True, type=Path)
    p_inst.add_argument("--vault", required=True, type=Path)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "plan":
            _print(plan(parse_manifest(args.manifest), make_opener()))
        elif args.cmd == "fetch":
            expect = {}
            for item in args.expect:
                pid, sep, tag = item.partition("=")
                if not sep or not ID_RE.match(pid) or not TAG_RE.match(tag):
                    raise SetupError(f"bad --expect {item!r}; use ID=TAG")
                expect[pid] = tag
            _print(fetch(parse_manifest(args.manifest), expect, args.out, set(args.allow_no_digest),
                         make_opener()))
        else:
            install(args.staging, args.vault)
    except SetupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
