// Apply the saved/system theme before CSS paints. No document data is stored.
(() => {
  const system = matchMedia("(prefers-color-scheme: dark)");
  let choice;
  try {
    const saved = localStorage.getItem("theme");
    if (saved === "light" || saved === "dark") choice = saved;
  } catch {}
  function apply(theme, remember = false) {
    const dark = theme === "dark";
    document.documentElement.classList.toggle("dark", dark);
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    document
      .querySelector('meta[name="theme-color"]')
      ?.setAttribute("content", dark ? "#102733" : "#f7f5ef");
    if (remember) {
      choice = theme;
      try {
        localStorage.setItem("theme", theme);
      } catch {}
    }
    document.dispatchEvent(new CustomEvent("telario-theme-change"));
  }
  window.TelarioTheme = { apply };
  apply(choice || (system.matches ? "dark" : "light"));
  system.addEventListener("change", (event) => {
    if (!choice) apply(event.matches ? "dark" : "light");
  });
})();
