"""Homepage blog section: the blog posts hardcoded as cards in one Squarespace Code block, with category filter pills.

Run: python3 build.py  -> code-block.html (paste into a Code block in place of the old blog carousel and its navy button)
                          preview.html    (the same block on a page, for review)
No scripts: the pills are radio buttons and the filtering is CSS. Hovering a card pops out who the post is for.
New posts do not appear by themselves: add them to POSTS below (newest first) and rebuild, or replace the block.
Cover images load from Squarespace's image CDN, so nothing needs uploading.
"""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape

CATS = [("perf", "Performance marketing"), ("brand", "Brand & content"), ("comm", "Social commerce"), ("ai", "AI & trends")]
TINT = {"perf": "#e3f1e8", "brand": "#fdf6d8", "comm": "#fde8ea", "ai": "#dff1f2"}   # behind each image while it loads
TAG_COLOURS = ["#96d1aa", "#ffefae", "#f8b6ba"]
SHOW_IN_ALL = 9   # "All" shows the newest nine; each category shows every post it has

# category and audience for each post, by its URL slug (newest first, matching the blog)
META = {
    "facebook-instagram-ads-cost-singapore": ("perf", ["Performance marketers", "Business owners"]),
    "meta-ads-agency-first-90-days": ("perf", ["Business owners", "Marketing managers"]),
    "chatgpt-advertising-digital-marketing-singapore-2026-majorform": ("ai", ["Performance marketers", "Brand managers"]),
    "tiktok-live-streaming-amp-the-rise-of-social-commerce-what-brands-need-to-know": ("comm", ["E-commerce teams", "Brand managers"]),
    "how-ai-is-changing-the-future-of-digital-marketing-2025": ("ai", ["Marketing managers", "Business owners"]),
    "the-complete-guide-to-the-digital-marketing-funnel-and-how-to-optimize-it-for-conversions-in-2025": ("perf", ["Marketing managers"]),
    "the-power-of-meta-interest-targeting-a-strategic-guide-for-smarter-campaigns": ("perf", ["Performance marketers"]),
    "smart-marketing-on-a-budget-a-strategic-guide-for-small-and-medium-businesses-in-singapore": ("brand", ["Business owners"]),
    "how-restaurants-and-food-brands-can-stand-out-with-digital-marketing": ("brand", ["Business owners"]),
    "the-20-digital-marketing-tools-every-smart-business-should-be-using-in-2025-and-which-ones-actually-move-the-needle": ("ai", ["Marketing managers"]),
    "how-to-turn-your-interior-design-portfolio-into-a-lead-machine-seo-social-amp-paid-strategies-that-work": ("brand", ["Business owners"]),
    "how-small-businesses-in-singapore-can-win-with-content-marketing-even-on-a-budget": ("brand", ["Business owners"]),
    "social-media-content-framework-70-20-10": ("brand", ["Social media managers", "Brand managers"]),
    "performance-marketing-vs-brand-marketing-how-to-choose-and-combine-for-long-term-growth": ("brand", ["Brand managers", "Performance marketers", "Founders"]),
    "the-power-of-first-party-data-why-its-your-businesss-most-valuable-asset-2025": ("perf", ["Marketing managers"]),
    "unlocking-growth-for-smbs-how-to-use-data-to-supercharge-your-marketing-for-better-results": ("perf", ["Business owners"]),
    "how-to-stay-ahead-in-social-media-key-trends-for-the-second-half-of-2025": ("brand", ["Social media managers"]),
    "marketing-profitability-101-what-your-agency-should-know-about-metrics-like-mer-roas-cac-ltv-and-more": ("perf", ["Business owners", "Performance marketers"]),
    "tiktok-vs-instagram-which-platform-should-your-business-prioritize-in-2025": ("brand", ["Social media managers", "Business owners"]),
    "find-the-right-social-media-marketing-agency-in-singapore-7-must-ask-questions": ("brand", ["Business owners"]),
}
POSTS = json.load(open(os.path.join(HERE, "posts.json")))   # title, url, cover image and date, read from the blog

def card(p, i):
    slug = p["u"].rsplit("/", 1)[1]
    cat, tags = META[slug]
    name = dict(CATS)[cat]
    pills = "".join(f'<span style="--c:{TAG_COLOURS[j % 3]};transition-delay:{j * .07:.2f}s">{e(t)}</span>' for j, t in enumerate(tags))
    img = f'<img src="{e(p["img"])}?format=750w" alt="" loading="lazy">' if p.get("img") else ""
    return (f'<a class="mf-hb__card c-{cat}{" mf-hb__old" if i >= SHOW_IN_ALL else ""}" href="{e(p["u"])}">'
            f'<span class="mf-hb__img" style="--t:{TINT[cat]}">{img}<span class="mf-hb__for" aria-label="For {e(", ".join(tags).lower())}">{pills}</span></span>'
            f'<span class="mf-hb__meta">{e(name)}<em>{e(p["d"])}</em></span><h3>{e(p["t"])}</h3>'
            f'<span class="mf-hb__go">Read the article <i aria-hidden="true">&rarr;</i></span></a>')

CSS = """
  .mf-hb { --ink: #233551; --deep: #04202c; --muted: #6b7180; --rule: rgba(35, 53, 81, .2); font-family: "Space Grotesk", system-ui, sans-serif; color: #3d4350; }
  .mf-hb * { box-sizing: border-box; }
  .mf-hb__bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px; margin-bottom: 22px; }
  .mf-hb__pills { display: flex; flex-wrap: wrap; gap: 8px; }
  .mf-hb input { position: absolute; opacity: 0; pointer-events: none; }
  .mf-hb label { cursor: pointer; border: 1px solid var(--rule); border-radius: 999px; padding: 8px 16px; font-size: 14px; font-weight: 500; color: var(--ink);
    transition: background .25s, color .25s, border-color .25s; }
  .mf-hb label:hover { border-color: var(--ink); }
  .mf-hb input:checked + label { background: var(--ink); border-color: var(--ink); color: #fff; }
  .mf-hb input:focus-visible + label, .mf-hb a:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
  .mf-hb__all { display: inline-flex; align-items: center; gap: 8px; padding: 10px 18px; border-radius: 999px; background: var(--deep); color: #fff !important;
    font-size: 14px; font-weight: 500; text-decoration: none !important; transition: background .25s, color .25s; }
  .mf-hb__all:hover { background: #96d1aa; color: var(--deep) !important; }
  /* a row of cards; a slice of the next card peeks in so it's clear the row scrolls */
  .mf-hb__row { display: grid; grid-auto-flow: column; grid-auto-columns: calc((100% - 48px) / 3.15); gap: 24px; overflow-x: auto; scroll-snap-type: x mandatory;
    padding-bottom: 10px; scrollbar-width: thin; scrollbar-color: rgba(35, 53, 81, .25) transparent; }
  @media (max-width: 767px) { .mf-hb__row { grid-auto-columns: 80%; gap: 16px; } }
  .mf-hb__card { display: flex; flex-direction: column; gap: 6px; scroll-snap-align: start; text-decoration: none !important; color: inherit; min-width: 0; }
  .mf-hb__img { position: relative; display: block; aspect-ratio: 4 / 3; border-radius: 16px; overflow: hidden; background: var(--t); margin-bottom: 8px; }
  .mf-hb__img img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: transform .6s cubic-bezier(.2, .8, .2, 1); }
  .mf-hb__card:hover .mf-hb__img img { transform: scale(1.05); }
  .mf-hb__meta { display: flex; gap: 12px; flex-wrap: wrap; font-size: 11px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: #00978d; }
  .mf-hb__meta em { font-style: normal; color: var(--muted); letter-spacing: .06em; }
  .mf-hb h3 { margin: 0; font-family: inherit; font-size: 19px; font-weight: 500; line-height: 1.3; letter-spacing: -.01em; color: var(--ink); text-transform: none; }
  .mf-hb h3 { background: linear-gradient(currentColor 0 0) 0 100% / 0 1px no-repeat; transition: background-size .35s; display: inline; }
  .mf-hb__card:hover h3 { background-size: 100% 1px; }
  .mf-hb__go { margin-top: auto; padding-top: 6px; font-size: 14px; font-weight: 500; color: var(--ink); }
  .mf-hb__go i { font-style: normal; display: inline-block; transition: transform .25s; }
  .mf-hb__card:hover .mf-hb__go i { transform: translateX(4px); }
  /* who the post is for: pops out over the image on hover, one pill after another */
  .mf-hb__for { position: absolute; left: 12px; right: 12px; top: 12px; display: flex; flex-wrap: wrap; gap: 6px; pointer-events: none; }
  .mf-hb__for span { font-size: 12px; font-weight: 500; line-height: 1; padding: 7px 11px; border-radius: 999px; background: var(--c); color: var(--deep);
    box-shadow: 0 8px 18px -10px rgba(4, 32, 44, .55); opacity: 0; transform: translateY(6px) scale(.85); transition: opacity .25s, transform .35s cubic-bezier(.2, .9, .3, 1.3); }
  .mf-hb__card:hover .mf-hb__for span, .mf-hb__card:focus-visible .mf-hb__for span { opacity: 1; transform: none; }
  @media (hover: none) { .mf-hb__for span { opacity: 1; transform: none; font-size: 11px; padding: 6px 9px; } }
  /* filtering: "All" shows the newest posts; a category shows every post in it */
  .mf-hb:has(#mf-hb-all:checked) .mf-hb__old { display: none; }
%s
  @media (prefers-reduced-motion: reduce) { .mf-hb * { transition: none !important; } }
"""

def build():
    rules = "\n".join(f"  .mf-hb:has(#mf-hb-{k}:checked) .mf-hb__card:not(.c-{k}) {{ display: none; }}" for k, _ in CATS)
    pills = '<input type="radio" name="mf-hb" id="mf-hb-all" checked><label for="mf-hb-all">All</label>' + "".join(
        f'<input type="radio" name="mf-hb" id="mf-hb-{k}"><label for="mf-hb-{k}">{e(n)}</label>' for k, n in CATS)
    block = ("<!-- MajorForm homepage blog section: your posts as cards, with category pills. Paste into a Code block in place of the old blog\n"
             "     carousel and its navy button (keep your heading above it), with Display Source turned off. No scripts.\n"
             "     New posts don't appear by themselves: add each new post here, or ask for an updated block. -->\n"
             f"<style>{CSS.replace("%s", rules)}</style>\n"
             '<div class="mf-hb">\n<div class="mf-hb__bar"><div class="mf-hb__pills" role="group" aria-label="Show articles about">' + pills + "</div>"
             '<a class="mf-hb__all" href="https://www.majorform.co/blog-1">Read all articles <span aria-hidden="true">&rarr;</span></a></div>\n'
             '<div class="mf-hb__row">' + "".join(card(p, i) for i, p in enumerate(POSTS)) + "</div>\n</div>\n")
    open(os.path.join(HERE, "code-block.html"), "w").write(block)
    open(os.path.join(HERE, "preview.html"), "w").write(
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Homepage Blog</title>"
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600&family=Space+Grotesk:wght@400;500&display=swap">'
        "<body style='margin:0;background:#fff'><main style='max-width:1180px;margin:0 auto;padding:48px clamp(16px,4vw,40px) 64px'>"
        "<div style='text-align:center;margin-bottom:26px;font-family:Space Grotesk,sans-serif'><h2 style='margin:0;font:600 clamp(30px,4vw,44px)/1.05 DM Sans,sans-serif;letter-spacing:-.035em;color:#233551'>Playbook for Growth Makers</h2>"
        "<p style='margin:10px 0 0;color:#3d4350'>Stories, strategies and tools from our in-market playbook for the modern marketer</p></div>"
        + block + "</main>")
    counts = {n: sum(1 for p in POSTS if META[p['u'].rsplit('/', 1)[1]][0] == k) for k, n in CATS}
    print(len(block) // 1024, "KB;", len(POSTS), "posts;", counts)

if __name__ == "__main__":
    build()
