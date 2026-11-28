// Accessibility choices, remembered in this browser (localStorage "roomv-a11y"):
// - stepFree: "Show the way" uses lifts instead of stairs (campus.json "step_free_routes", tools/campus3d/gen_routes.py)
// - dyslexic: the whole site in OpenDyslexic (web/fonts, SIL Open Font License), a font made for readers with dyslexia
// Importing this module applies the font at once, so every page that imports it shows the chosen font.
const KEY = "roomv-a11y";

function load() {
  try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch { return {}; }
}

const prefs = { stepFree: false, dyslexic: false, ...load() };

function apply() {
  document.documentElement.classList.toggle("dyslexic", Boolean(prefs.dyslexic));
}

export const a11y = (key) => Boolean(prefs[key]);

export function setA11y(key, on) {
  prefs[key] = Boolean(on);
  try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch { /* private mode: only this page load */ }
  apply();
}

apply();
