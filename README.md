# Sayyed Gous Meera | Portfolio

Static multi-page portfolio (HTML, CSS, vanilla JS). `build.py` only generates the pages; Vercel needs no build step.

## Before launch checklist
- [ ] Add a professional photo: `assets/images/profile.jpg` (portrait, about 800x1000)
- [ ] Add a clean r&eacute;sum&eacute; PDF (no home address / DOB): `assets/resume/Sayyed-Gous-Meera-Resume.pdf`
- [ ] Add `assets/images/og-image.png` (1200x630) for link previews
- [ ] If you add a custom domain, change `SITE` at the top of `build.py` and run `python build.py`
- [ ] Add project cover images in `assets/images/projects/` and reference them in `js/data/projects.js`
- [ ] Add LinkedIn link (footer + contact page) once available

## Edit content
- Projects: `js/data/projects.js`
- Colours / fonts / spacing: `css/variables.css`
- Dark mode palette: `[data-theme="dark"]` block in `css/variables.css`

## Run locally
Paths are root-relative (`/css/...`, `/about`), so do not double-click the HTML files. Run `npx serve .` in this folder (it supports clean URLs) and open the address it prints.

## Rebuild pages
`python build.py` regenerates the HTML, `sitemap.xml`, `robots.txt`, `vercel.json` and this README. Edit text and SEO in `build.py`, not in the HTML files.

## Deploy
Drag the folder to Netlify, or push to GitHub and import into Vercel / GitHub Pages.
