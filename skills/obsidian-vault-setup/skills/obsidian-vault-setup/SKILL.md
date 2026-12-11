---
name: obsidian-vault-setup
description: >-
  Use when the user asks to set up, create or start a new Obsidian vault from
  one of their stored vault templates (such as the work vault), or asks to
  draft a manifest for a new vault template.
license: MIT
---
# Obsidian vault setup

Create a new Obsidian vault from a template stored in this skill. The vault is the template exactly as shipped, plus each plugin's latest release, downloaded and checked against the SHA-256 digest GitHub publishes, or against a known hash in the template's manifest for a release GitHub publishes no digest for. Everything inside Obsidian that only the user can do comes back as a numbered list.

Paths below are relative to this skill's folder. Run scripts through `python3`.

## What's stored here

- `templates/<name>-template/`: a template vault. It has no plugin code (`main.js`, `manifest.json`, `styles.css`), and empty folders hold a `.keep` file.
- `templates/<name>-template.md`: its manifest: what the vault is for, the minimum Obsidian version, the plugins and their GitHub repositories, optional known hashes for releases GitHub publishes no digest for, the check command, the in-app steps and the manual checklist. A template isn't offered when its manifest is missing, or lacks `## Plugins`, `## Check`, `## In-app steps` or `## Manual checklist`; say which template and what's missing.
- `checks/<name>-template/`: the template's check script and manual checklist.
- `scripts/fetch_plugins.py`: `plan`, `fetch` and `install` for plugins. It needs the network for `plan` and `fetch`.

## Setting up a vault

Work through these steps in order. The only writes happen in steps 4 and 5, after the user's yes in step 3.

1. **Pick the template.** Read every `templates/*-template.md` that has a matching folder. If the user named one ("a work vault"), use it. Otherwise, with one, name it; with more, list each with its purpose line and ask which, then wait.
2. **Pick the destination.** Ask where the vault should go, unless the user said, and turn it into an absolute path (expand `~`). The path must not exist, or must be an empty folder. If it's a file, a link, or a folder with anything in it, refuse and ask for another path. Never offer to build inside it, merge into it, move its contents or delete anything there.
3. **Propose the batch.** Run `python3 scripts/fetch_plugins.py plan --manifest templates/<name>-template.md`. It reads GitHub's release data and downloads nothing. Then send one proposal and wait for a yes:
   - the template and the destination
   - each plugin with the tag it will install and how each file is checked: GitHub's digest, or `known hash` from the manifest. A file marked `no digest` or `missing` blocks setup. This happens when a plugin publishes a new release without a GitHub digest and the manifest has no known hash for that tag. Say so, and offer two choices: wait for a release with a digest, or install that plugin without a check, only if the user names it and says yes.
   - the commands from steps 4 and 5, with the real paths and tags
   End with "Set up the vault?" and nothing else.
4. **Download and check, before anything is copied.** Run `python3 scripts/fetch_plugins.py fetch --manifest templates/<name>-template.md --out <staging> --expect <id>=<tag> ...` with exactly the approved tags, and `--allow-no-digest <id>` only for plugins the user approved. `<staging>` is an absolute path that doesn't exist yet, outside the destination, for example from `mktemp -u /tmp/opencode/vault-plugins.XXXXXX`. If it exits non-zero, stop and pass on its message. Nothing has been copied, so there's nothing to undo.
5. **Copy and install.** Check again that the destination doesn't exist or is an empty folder; if anything appeared there, stop. Then `mkdir -p <destination>` and `cp -a templates/<name>-template/. <destination>`, which copies the template's contents, including `.obsidian`, into the folder whether or not it existed. Then delete the `.keep` files inside the new vault only, check that `.obsidian/` has no `workspace*.json`, and run `python3 scripts/fetch_plugins.py install --from <staging> --vault <destination>`. If a step fails, stop and say which.
6. **Check.** Run the manifest's check command on the new vault and show each FAIL line, or say all checks passed.
7. **Reply** with the installed plugins, their tags and SHA-256s (from the `fetch` output), then the manifest's in-app steps as a numbered list, then the path of the manual checklist.

## Rules

- The vault is the template as shipped. Don't add notes, a daily note or starter content, and don't change settings.
- Never write inside a stored template, and never open one in Obsidian.
- Never configure sync, enter credentials or switch on Templater's new-file trigger.
- Download only through `fetch_plugins.py`, only the tags the user approved, and only after the yes in step 3. Never install a file whose hash doesn't match.
- An earlier yes doesn't carry over: a changed destination, template or tag needs a new proposal.

## Drafting a manifest for a new template

Only when the user asks, for a folder in `templates/` that ends in `-template` and has no manifest:

1. Read the template's `99 System/README.md` and `.obsidian/community-plugins.json`.
2. Draft `templates/<name>-template.md` with the same sections as `templates/work-template.md`. Take plugin repositories and known hashes only from the template's README or the user. If a repository isn't named there, ask; never guess one, and never compute a known hash from a download yourself.
3. Show the full draft and the path, and write it only after the user's yes. The manifest sits beside the template folder, so the template itself doesn't change.
