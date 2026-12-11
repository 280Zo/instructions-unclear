<%*
// Templater runs this once at startup (Settings, Templater, Enable startup templates).
// It picks one picture or video a day from 99 System/Wallpapers and makes it Hearth's background.
// Dashboards set to a color, the weather or similar keep their own background.
const folder = "99 System/Wallpapers";
const images = ["jpg", "jpeg", "png", "webp", "gif", "avif"];
const videos = ["mp4", "webm", "mov"];
const hearth = app.plugins.getPlugin("hearth");
const dir = app.vault.getAbstractFileByPath(folder);
if (hearth?.settings && Array.isArray(dir?.children)) {
  const files = dir.children
    .filter((f) => typeof f.extension === "string" && [...images, ...videos].includes(f.extension.toLowerCase()))
    .sort((a, b) => a.path.localeCompare(b.path));
  if (files.length > 0) {
    const now = new Date();
    const day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000);
    const pick = files[day % files.length];
    const kind = videos.includes(pick.extension.toLowerCase()) ? "video" : "image";
    const ours = (bg) => !bg || bg.kind === "default" ||
      ((bg.kind === "image" || bg.kind === "video") && (!bg.value || bg.value.startsWith(folder + "/")));
    let changed = false;
    if (ours({ kind: hearth.settings.backgroundKind, value: hearth.settings.backgroundValue }) &&
        (hearth.settings.backgroundKind !== kind || hearth.settings.backgroundValue !== pick.path)) {
      hearth.settings.backgroundKind = kind;
      hearth.settings.backgroundValue = pick.path;
      changed = true;
    }
    for (const board of hearth.settings.dashboards ?? []) {
      if (board.background && ours(board.background) &&
          (board.background.kind !== kind || board.background.value !== pick.path)) {
        board.background = { ...board.background, kind, value: pick.path };
        changed = true;
      }
    }
    if (changed && typeof hearth.saveSettings === "function") {
      await hearth.saveSettings();
    }
  }
}
-%>
