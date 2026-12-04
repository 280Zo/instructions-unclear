# obsidian-vault-setup

A skill that creates a new Obsidian vault from a template stored in the skill. The work vault is the first template; others, such as a home vault, can be added beside it.

The repo stores each template without plugin code. At setup time the skill looks up each plugin's latest GitHub release, shows you the versions, and after your yes downloads them and checks every file against the SHA-256 digest GitHub publishes. Older releases without a GitHub digest are checked against a known hash recorded in the template's manifest for that exact version; with neither, setup stops and asks. All plugins are downloaded and checked before the template is copied, so a failed download never leaves a half-built vault. It then runs the template's check script and gives you the steps only you can do inside Obsidian.

## Install

From the repo root:

```bash
npx rulesync@43.17.0 generate --global --targets opencode,claudecode --features skills --input-roots skills/obsidian-vault-setup
```

Swap `--targets` for your tools. The `default` and `work` groups include it.

## Use

| Ask | It does |
|---|---|
| "Set up a new work vault at ~/Work" | Lists the plugin versions it will install, then copies the template, installs the plugins, runs the check and lists the in-app steps |
| "Draft a manifest for the home template" | Reads the template's README and plugin list, shows a draft manifest, and writes it after your yes |

It refuses a destination that exists and isn't empty. The new vault is the template as shipped: no starter notes and no daily note. Setup needs network access to GitHub for the plugin download.

What's in the folder:

| Path | What it is |
|---|---|
| `templates/work-template/` | The work vault, without plugin code. Empty folders hold a `.keep` file, which setup removes |
| `templates/work-template.md` | The template's manifest: purpose, minimum Obsidian version, plugins and their repositories, known hashes for releases without a GitHub digest, check command, in-app steps |
| `checks/work-template/` | The template's check script (`--template` checks the stored master) and the manual checklist |
| `scripts/fetch_plugins.py` | `plan`, `fetch` and `install` for plugins, standard library only |

The stored `templates/work-template` is the master. Change it in the repo, never in a vault, and run `python3 checks/work-template/check_vault.py --template templates/work-template` from the skill folder afterward. Never open it in Obsidian: that writes machine state into it.

## For agents: install, remove and update

### Install

- The [`default`](../../groups/README.md#default) and [`work`](../../groups/README.md#work) groups install it globally. For this folder alone, use the command under [Install](#install).
- Python 3.10 or newer runs the scripts. Nothing else is installed.
- To verify, start a new session and confirm the skills list includes `obsidian-vault-setup`. `python3 -B -m unittest tests.test_obsidian_vault_setup` from the repo root tests the scripts without network access.

### Remove

Follow [Removing or replacing a component](../../AGENTS.md#removing-or-replacing-a-component). `delete: false` leaves `obsidian-vault-setup` in each tool's skills folder; delete it only with approval. Vaults it created belong to the user and stay.

### Update

The skill is written for this repo. The Seashell theme in `templates/work-template/.obsidian/themes/Seashell/` is an unchanged copy of an upstream commit (see [Origin](#origin)); recheck it with [Check for updates](../../AGENTS.md#check-for-updates). Plugins aren't stored, so there are no plugin pins to update. When a template changes, its check script must pass with `--template`, and `tests/test_obsidian_vault_setup.py` must pass.

## For agents: routing and updates

- No line in [`rules/routing`](../../rules/routing/rules/routing.md): no other installed skill creates vaults. Notes inside a vault are `md-note-organizer`'s job.
- Don't add a per-skill routing rule to this folder.

## Origin

Written for this repo. [MIT](../../LICENSE), © 280Zo. The Seashell theme files are an unchanged copy of [gabrielfrimodig/obsidian-seashell](https://github.com/gabrielfrimodig/obsidian-seashell) at commit `54f09be803708af16dbdf5b9de7ed8ad6ccbef8c`. [MIT](../../THIRD_PARTY_LICENSES.md#gabrielfrimodigobsidian-seashell), © 2026 Gabriel Frimodig. Plugins are downloaded from their own repositories at setup and aren't distributed here.
