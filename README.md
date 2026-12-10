# Ellen Calaor · Media Buyer Portfolio (for hiring managers)

Live at https://yngclr.github.io/ellen-media-buyer/

Separate from the med spa portfolio on purpose: never link to it, never mention Telemed.
After every build run `python3 check_site.py` — it fails on banned words or wrong preview links.

Booking: same Apps Script as the med spa site. This site sends `kind: 'hire'`, so invites say "Intro call". The script in `booking/Code.gs` must be the deployed version for that label to work; it behaves the same as before for the med spa site.

Static site (HTML/CSS/JS). Pages are generated from `src/` and `data.py`.

- Edit text in `src/pages/*.html`, shared sections in `src/parts/`, layout in `src/layout.html`
- Case studies, experience, funnels, reels: `data.py`; creative gallery: `gallery.json`; chart data: `series.json`
- Design: `assets/css/style.css` (colors and fonts at the top under `:root`); motion: `assets/js/main.js`
- Rebuild after any edit: `python3 build.py` (writes the root `*.html` files)
- Preview: `python3 -m http.server 8080`, then open http://localhost:8080
