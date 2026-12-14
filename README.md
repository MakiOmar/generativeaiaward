# Global Generative AI Award | Cycle Five 2027
Source handover, version 9, 14 December 2026
Commit e93aea113ac711e19b0d1a1d83f210b76b561c13

## Preview
Extract the entire ZIP. In the directory containing this README, run
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
On Windows with the Python launcher, use
    py -3 -m http.server 8000 --bind 127.0.0.1 --directory dist
Visit http://127.0.0.1:8000/ and http://127.0.0.1:8000/apply-now/
Use the server root for dist because the site uses root-relative URLs.
Opening index.html directly or serving from a nested URL will break navigation.
Use sample data. Stop the local server with Ctrl+C.

## Source and rebuild
The complete static preview is in dist/. Keep this directory when rebuilding.
Run python3 -X utf8 build.py from this directory (Windows: py -3 -X utf8 build.py).
Python 3.10+ with standard library is sufficient. No npm dependencies.
build.py generates HTML and dist/categories.js using home.html, form.html and dist/main.js.
Keep template line structure and the projects array intact. The generator reads fixed line ranges and text patterns.
Edit source templates and regenerate rather than editing generated HTML.
CSS, JS other than categories.js, the logo, worksheet and calendar in dist are source assets.
The package excludes platform-specific project identity, credentials and Git history.

## WordPress implementation
This static preview is a reference for conversion. Do not install it as a WordPress theme.
Preserve page slugs and test redirects on staging. Configure the actual HTTP 404 and permanent redirects on the server.
Review preview wording, draft legal text, dates, prices, noindex tags and all links before production.
The application saves text locally in the browser. Files must be reattached on return.
Production requires secure server storage, PDF validation (one PDF up to 30 MB per project),
server-side pricing and deadline checks, payment confirmation, email delivery and official entry IDs.
The contact form opens the visitor's email application.
