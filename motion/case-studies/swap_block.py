"""Refresh one block (its code and live preview) on code-page.html from a built file. Usage: python3 swap_block.py oatcs-1 oatside/01-hero.html"""
import html, sys
bid, src = sys.argv[1], sys.argv[2]
page = open("code-page.html").read(); code = open(src).read()
tag = f'<pre id="code-{bid}" tabindex="0">'
a = page.index(tag) + len(tag); b = page.index("</pre>", a); page = page[:a] + html.escape(code, quote=False) + page[b:]
sec = page.index(f'id="{bid}"'); end = page.index("</section>", sec)
if '<div class="frame"' in page[sec:end]:
    fa = page.index('<div class="frame"', sec); fa = page.index(">", fa) + 1; fb = page.index('</div>\n    <div class="codebox">', fa); page = page[:fa] + code + page[fb:]
open("code-page.html", "w").write(page); print("refreshed", bid)
