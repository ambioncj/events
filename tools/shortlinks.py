"""Builds the short links (/ig/, /tt/ ...) as full copies of index.html.

A copy loads in one hop, where a redirect page made the phone load two pages.
A first script swaps the address back to the tagged home URL before anything
else loads, and file paths are made absolute, so analytics and links behave exactly as on the home page.
Run after editing index.html (the GitHub Action also runs it on every push).
"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
LINKS = dict(a.split("=", 1) for a in sys.argv[1:])
src = (ROOT / "index.html").read_text(encoding="utf-8")
# make relative files absolute, since the browser starts fetching them before the address swap
src = re.sub(r"""(["'(`])(assets/|data/|site\.webmanifest)""", r"\1/\2", src)
head = src.index("<head>") + len("<head>")
for d, query in LINKS.items():
    tag = ('\n<script>history.replaceState(null,"","/' + query + '"+location.hash)</script>'
           '\n<meta name="robots" content="noindex">')
    out = ROOT / d / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(src[:head] + tag + src[head:], encoding="utf-8")
    print("built", d)
