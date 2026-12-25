"""Copy the two theme stylesheets into index.html, between its theme markers.

Run `make theme` after changing anything in design/*.css. `make test` fails
when the copy in index.html is out of date.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = "/* theme:start */\n", "/* theme:end */"

page = ROOT / "index.html"
text = page.read_text(encoding="utf-8")
css = "".join((ROOT / "design" / name).read_text(encoding="utf-8").rstrip() + "\n"
              for name in ("startr-style-1.5.0.min.css", "plante.css"))
assert "</style" not in css
head, rest = text.split(START, 1)
page.write_text(head + START + css + END + rest.split(END, 1)[1], encoding="utf-8")
