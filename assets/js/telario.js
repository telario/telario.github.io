// Theme controls use the same preference as the original Nesso template.
const themeButtons = document.querySelectorAll("[data-theme-toggle]");
function refreshThemeButtons() {
  const dark = document.documentElement.classList.contains("dark");
  themeButtons.forEach((button) => {
    button.hidden = false;
    button.setAttribute("aria-pressed", String(dark));
    button.setAttribute(
      "aria-label",
      dark ? button.dataset.labelLight : button.dataset.labelDark,
    );
    button.title = button.getAttribute("aria-label");
  });
}
themeButtons.forEach((button) =>
  button.addEventListener("click", () => {
    window.TelarioTheme?.apply(
      document.documentElement.classList.contains("dark") ? "light" : "dark",
      true,
    );
  }),
);
document.addEventListener("telario-theme-change", refreshThemeButtons);
refreshThemeButtons();
// Adapted from the Nesso template: responsive menu and progressive scroll reveal.
const toggle = document.querySelector(".menu-toggle");
const menu = document.querySelector("#site-menu");
function closeMenu() {
  menu?.classList.remove("is-open");
  toggle?.setAttribute("aria-expanded", "false");
}
toggle?.addEventListener("click", () => {
  const open = toggle.getAttribute("aria-expanded") !== "true";
  toggle.setAttribute("aria-expanded", String(open));
  menu?.classList.toggle("is-open", open);
});
document.addEventListener("keydown", (event) => {
  if (
    event.key === "Escape" &&
    toggle?.getAttribute("aria-expanded") === "true"
  ) {
    closeMenu();
    toggle.focus();
  }
});
menu
  ?.querySelectorAll("a")
  .forEach((link) => link.addEventListener("click", closeMenu));
matchMedia("(min-width: 851px)").addEventListener("change", (event) => {
  if (event.matches) closeMenu();
});
const contents = document.querySelector(".article-toc");
if (contents) {
  const list = contents.querySelector("nav");
  document.querySelectorAll(".prose h2[id]").forEach((heading) => {
    const link = document.createElement("a");
    link.href = "#" + heading.id;
    link.textContent = heading.textContent;
    list.append(link);
  });
  contents.hidden = !list.childElementCount;
}
if (
  "IntersectionObserver" in window &&
  !matchMedia("(prefers-reduced-motion: reduce)").matches
) {
  document.documentElement.classList.add("js-motion");
  const observer = new IntersectionObserver(
    (entries) =>
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.remove("pending");
          entry.target.classList.add("active");
          observer.unobserve(entry.target);
        }
      }),
    { threshold: 0.08 },
  );
  document.querySelectorAll(".reveal").forEach((element) => {
    element.classList.add("pending");
    observer.observe(element);
  });
}
