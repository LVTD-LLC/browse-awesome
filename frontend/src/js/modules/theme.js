const STORAGE_KEY = "theme";

export function initTheme(root = document) {
  applyTheme(currentTheme());
  syncControls();

  root.querySelectorAll("[data-theme-toggle]").forEach((button) => {
    button.addEventListener("click", () => setTheme(currentTheme() === "dark" ? "light" : "dark"));
  });

  // Explicit choices, including handing control back to the operating system.
  root.querySelectorAll("[data-theme-set]").forEach((button) => {
    button.addEventListener("click", () => setTheme(button.dataset.themeSet));
  });

  if (window.matchMedia) {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", () => {
      if (!storedTheme()) {
        applyTheme(currentTheme());
        syncControls();
      }
    });
  }
}

function setTheme(choice) {
  if (choice === "light" || choice === "dark") {
    localStorage.setItem(STORAGE_KEY, choice);
  } else {
    localStorage.removeItem(STORAGE_KEY);
  }
  applyTheme(currentTheme());
  syncControls();
}

function preferredTheme() {
  if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
    return "dark";
  }
  return "light";
}

function storedTheme() {
  const stored = localStorage.getItem(STORAGE_KEY);
  return stored === "light" || stored === "dark" ? stored : "";
}

function currentTheme() {
  return storedTheme() || preferredTheme();
}

function applyTheme(theme) {
  document.documentElement.classList.toggle("dark", theme === "dark");
}

function syncControls() {
  document.querySelectorAll("[data-theme-toggle]").forEach(updateButton);
  const choice = storedTheme() || "system";
  document.querySelectorAll("[data-theme-set]").forEach((button) => {
    button.setAttribute("aria-pressed", button.dataset.themeSet === choice ? "true" : "false");
  });
}

function updateButton(button) {
  const theme = currentTheme();
  button.querySelectorAll("[data-theme-icon]").forEach((icon) => {
    icon.classList.toggle("hidden", icon.dataset.themeIcon !== theme);
  });

  const label = button.querySelector("[data-theme-label]");
  if (label) {
    label.textContent = theme === "dark" ? "Dark" : "Light";
  }

  button.setAttribute("aria-label", theme === "dark" ? "Switch to light mode" : "Switch to dark mode");
}
