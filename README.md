# Global Generative AI Award | Cycle Five 2027
Source handover, Portable relative-links edition, 14 December 2026
Based on commit 4131acfca64850fa5d2dfaf17e93cb96b3a0e8dc

## Preview
Extract the entire ZIP. In the directory containing this README, run
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
On Windows with the Python launcher, use
    py -3 -m http.server 8000 --bind 127.0.0.1 --directory dist
Visit http://127.0.0.1:8000/ and http://127.0.0.1:8000/apply-now/
You can also open dist/index.html directly or put dist under any web subdirectory.
Use HTTP for full testing. Browsers may restrict video captions and storage on file URLs.
Keep the folder structure intact. All generated internal paths are relative to each page.
Navigation includes explicit index.html filenames for offline browsing.
External URLs, email links and in-page fragments retain their original destinations.
Use sample data. Stop the local server with Ctrl+C.

## Source and rebuild
The complete static preview is in dist/. Keep this directory when rebuilding.
Run python3 -X utf8 build.py from this directory (Windows: py -3 -X utf8 build.py).
Python 3.10+ with standard library is sufficient. No npm dependencies.
build.py generates HTML and dist/categories.js using home.html, form.html and dist/main.js.
relative_paths.py converts template paths after the winner pages are generated.
Template references starting with ./ are relative to dist before this step.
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

## Voices of Our Winners
build.py calls voices.py after generating the pages. Keep voices.json and voices.py
beside build.py, and preserve dist/voices when rebuilding. It contains three full
web-optimized MP4s, three JPG posters and three WebVTT English caption files.
Nexdata's statement and the English transcripts are in voices.json.
Serve .vtt as text/vtt and MP4 as video/mp4 with byte range support.
The implementation supersedes the earlier draft integration notes. Do not run
an extra copy of voices.py. Review ./index.html#voices, ./benefits-for-winners/index.html#voices,
the directory, 2023 and 2026 results, and the four corresponding profiles.
