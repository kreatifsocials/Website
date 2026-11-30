// Kreatif — small progressive enhancements. The site works without JavaScript.

// Mobile menu
const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("main-nav");
if (toggle && nav) {
  const setOpen = (open) => {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    nav.classList.toggle("is-open", open);
  };
  toggle.addEventListener("click", () => setOpen(toggle.getAttribute("aria-expanded") !== "true"));
  nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setOpen(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
}

// Hero video: pick a size that fits the screen, and skip it for visitors who prefer reduced motion
// or have data saver on (the poster image shows instead).
const video = document.querySelector(".hero-media video");
if (video) {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = navigator.connection && navigator.connection.saveData;
  if (!reduce && !saveData) {
    const src = window.innerWidth > 900 ? video.dataset.srcLarge : video.dataset.srcSmall;
    video.src = src;
    video.play().catch(() => {});
  }
}
