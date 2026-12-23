A work vault: capture into a daily note, let md-note-organizer process the inbox, and file notes by type into Projects, Areas, Resources and Archive.

Minimum Obsidian version: 1.15.1

## Plugins

| Plugin id | Repository |
|---|---|
| obsidian-tasks-plugin | obsidian-tasks-group/obsidian-tasks |
| dataview | blacksmithgu/obsidian-dataview |
| templater-obsidian | SilentVoid13/Templater |
| quickadd | chhoumann/quickadd |
| hearth | ondreu/Hearth |
| omnisearch | scambier/obsidian-omnisearch |
| editing-toolbar | PKM-er/obsidian-editing-toolbar |
| obsidian-linter | platers/obsidian-linter |
| remotely-save | remotely-save/remotely-save |
| janitor | Canna71/obsidian-janitor |
| calendar-hub | hwy1dot0/calendar-hub |
| nldates-obsidian | community-archive/nldates |
| open-tab-settings | jesse-r-s-hines/obsidian-open-tab-settings |

## Known hashes

For releases GitHub publishes no digest for. Setup uses a row only when the release tag matches exactly. Recorded from each release on 2026-12-01.

| Plugin id | Tag | File | SHA-256 |
|---|---|---|---|
| dataview | 0.5.70 | main.js | 6bb1cf7010afad830e73575fca0e2bfbd3279c562e3d9d24f2d2f45161eb7d00 |
| dataview | 0.5.70 | manifest.json | 9235db47112da81b85591c79ecb9ae2574e5e72207056e976472f90616286185 |
| dataview | 0.5.70 | styles.css | 3306dd9032e00f989ba7233a37fd255bc4d3f4340cee661762e952f3f6aa1de9 |
| remotely-save | 0.5.25 | main.js | b3afbd27f15188b9784618c958607869baa434dc0abcf072774f99362c11fa04 |
| remotely-save | 0.5.25 | manifest.json | 71d9c0b616003f3a696880e7aa88296e5b31555757e933a12d2900b96c4caa90 |
| remotely-save | 0.5.25 | styles.css | 87584e7d538ca58c527afbb2625b09ea282bcae7bf784b7cce33ca92e9e0dfb3 |

## Check

`python3 checks/work-template/check_vault.py <vault>`

## In-app steps

Steps 4 to 8 are per device: repeat them on each computer that opens the vault.

1. In Obsidian, choose Open folder as vault and pick the new vault folder.
2. When Obsidian asks whether to trust the plugins, choose Trust author and enable plugins. If you missed it, go to Settings, Community plugins and turn off Restricted mode.
3. In Settings, Templater, check that Trigger Templater on new file creation is off.
4. Hearth comes preset (title hidden, cards and background at 80% opacity), so don't run its first-run wizard. Disable external calls (Settings, Hearth, Behaviour, Privacy & network) is off, because the Today card's Hacker News and World Tension views go online; turn it on to keep the dashboard offline. For a daily background, put pictures or videos in `99 System/Wallpapers/` and turn on Enable startup templates in Settings, Templater.
5. In Settings, Core plugins, File recovery, set the history length to 30 days.
6. Back up the vault folder somewhere that isn't this computer, on a schedule you'll keep, and test a restore once. Check what your employer allows first.
7. Only if you need the vault on more than one device and your employer allows the service: back up first, then set up Remotely Save with an encryption password kept in your password manager. Run one manual sync before turning on scheduled sync.
8. Let Omnisearch build its index, then try Vault search from the command palette.
9. Janitor comes preset (runs at startup and asks first; orphan files, empty notes ignoring frontmatter, big files and expired notes; `99 System` Templates, Bases, Wallpapers and Scripts and `03 Resources/Work Memes` excluded; removed files go to the Obsidian trash). Check it in Settings, Janitor.
10. Check the hotkeys (Alt+C adds to today's daily note, Alt+D opens it, Ctrl+Shift+8 toggles a bullet list, Ctrl+Shift+F opens Omnisearch, Ctrl+Shift+H opens the Hearth dashboard) and that the SeaShells colors loaded (tan text, cyan links, dark blue background).
11. Work through the manual checklist once.

## Manual checklist

`checks/work-template/manual-checklist.md`
