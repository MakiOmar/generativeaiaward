"""Resolve site-relative template paths into portable page-relative links."""
import posixpath
import re
from urllib.parse import urlsplit, urlunsplit

URL = re.compile(r"""(\b(?:href|src|poster|action|formaction|data-src)=["']|;url=)(\./[^"'<>\s]*)""", re.I)

def localize(page, root):
    start = page.parent.relative_to(root).as_posix()
    def replace(match):
        parsed = urlsplit(match[2])
        target = parsed.path
        if target.endswith('/'):
            target += 'index.html'
        relative = posixpath.relpath(target, start)
        if not relative.startswith('../'):
            relative = './' + relative
        return match[1] + urlunsplit(('', '', relative, parsed.query, parsed.fragment))
    page.write_text(URL.sub(replace, page.read_text(encoding='utf8')), encoding='utf8')
