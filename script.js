// Kreatif — site interactions
document.documentElement.classList.add("js");

// Where contact form submissions go. Replace with your real inbox,
// or swap the submit handler for a form service (Formspree, Netlify Forms, etc.).
const CONTACT_EMAIL = "hello@kreatif.agency";

// Footer year
document.getElementById("year").textContent = new Date().getFullYear();

// Header border on scroll
const header = document.querySelector(".site-header");
const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 10);
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

// Mobile menu
const toggle = document.querySelector(".nav-toggle");
const menu = document.getElementById("nav-menu");
const setMenu = (open) => {
  toggle.setAttribute("aria-expanded", String(open));
  toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  menu.classList.toggle("is-open", open);
};
toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
document.addEventListener("keydown", (e) => e.key === "Escape" && setMenu(false));

// Reveal on scroll + stat counters
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const countUp = (el) => {
  const target = Number(el.dataset.count);
  if (reduceMotion) { el.textContent = target; return; }
  const duration = 1400;
  const start = performance.now();
  const tick = (now) => {
    const p = Math.min((now - start) / duration, 1);
    el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
    if (p < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
};

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      const num = entry.target.querySelector("[data-count]");
      if (num) countUp(num);
      observer.unobserve(entry.target);
    });
  },
  { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
);
document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

// Testimonials carousel
const slides = document.querySelectorAll(".testimonial");
const dots = document.querySelectorAll(".dot");
let current = 0;
let timer;
const show = (i) => {
  current = i;
  slides.forEach((s, idx) => s.classList.toggle("is-active", idx === i));
  dots.forEach((d, idx) => {
    d.classList.toggle("is-active", idx === i);
    d.setAttribute("aria-selected", String(idx === i));
  });
};
const autoplay = () => {
  clearInterval(timer);
  if (!reduceMotion) timer = setInterval(() => show((current + 1) % slides.length), 6000);
};
dots.forEach((d, i) => d.addEventListener("click", () => { show(i); autoplay(); }));
autoplay();

// Contact form: validates, then opens the visitor's email client with the message prefilled.
const form = document.getElementById("contact-form");
const status = form.querySelector(".form-status");

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const required = [...form.querySelectorAll("[required]")];
  let valid = true;
  required.forEach((field) => {
    const ok = field.type === "email"
      ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(field.value.trim())
      : field.value.trim() !== "";
    field.classList.toggle("is-invalid", !ok);
    if (!ok) valid = false;
  });

  if (!valid) {
    status.textContent = "Please fill in your name, a valid email and a short message.";
    status.className = "form-status is-error";
    return;
  }

  const data = new FormData(form);
  const interests = data.getAll("interest").join(", ") || "Not specified";
  const body = [
    `Name: ${data.get("name")}`,
    `Email: ${data.get("email")}`,
    `Company: ${data.get("company") || "-"}`,
    `Interested in: ${interests}`,
    "",
    data.get("message"),
  ].join("\n");

  const subject = `New project enquiry from ${data.get("name")}`;
  window.location.href = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

  status.textContent = "Thanks! Your email app should open with your message ready to send.";
  status.className = "form-status is-success";
  form.reset();
});
