# Kreatif — agency website

A static, single-page website for the Kreatif marketing agency. Plain HTML, CSS and JavaScript with no build step.

## Files

- `index.html`: page content and structure
- `styles.css`: all styling, including responsive breakpoints
- `script.js`: mobile menu, scroll animations, stat counters, testimonial carousel and contact form
- `assets/favicon.svg`: browser tab icon

## Preview locally

Open `index.html` in a browser, or run a local server:

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Before going live

- Replace the placeholder case studies, stats and testimonials in `index.html` with real ones.
- Set the real email and phone in the Contact section, and `CONTACT_EMAIL` in `script.js`.
- Add social profile URLs in the footer (currently `#`).
- The contact form opens the visitor's email app. For submissions straight to an inbox, connect a form service such as Formspree or Netlify Forms.

## Deploy

Any static host works: GitHub Pages (Settings → Pages → deploy from this branch), Netlify, Vercel or Cloudflare Pages.
