"""Builds code-page.html: copy-ready steps for the Social Media Management page, from blocks/."""
import os
from html import escape as e
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "blocks")
rd = lambda n: open(os.path.join(B, n)).read()
vids = sorted(f for f in os.listdir(os.path.join(HERE, "videos")) if f.endswith(".mp4"))
steps = [
 ("upload", "Step 0", "Upload the 17 new videos",
  "Download each file (link below), then upload it through a link on any page: select some text, add a link, choose <strong>File</strong> and upload. Keep each name exactly as it is (lowercase). The blocks play them from <code>/s/&lt;name&gt;.mp4</code>. The six videos from The Generation Clean are already uploaded, so skip those.", rd("uploads.txt"), "Upload list"),
 ("settings", "Step 1", "Page settings",
  "Open <strong>Page Settings</strong> on the Social Media Management page and update the SEO title and description. The URL and your hero stay as they are.", rd("page-settings.txt"), "Copy each line into Page Settings"),
 ("header", "Step 2", "Page header: schema, heading size and video player",
  "Paste into <strong>Page Settings › Advanced › Page Header Code Injection</strong>, below anything already there (keep the pillar dots code if it lives here). It adds the Service, breadcrumb and FAQ schema, matches the block headings to your H2 size, plays the videos, runs the story reel and the sound buttons, and brings in the service cards.", rd("header.html"), "Paste into Page Header Code Injection"),
]
blocks = [("01-strip.html", "Video strip", "Add a new section <strong>directly under the hero</strong>. Set its background colour to <strong>#17140c</strong> (the hero's own colour) and its top and bottom padding to small, so the strip reads as part of the hero."),
 ("02-handle.html", "What we handle", "New section, white background. This replaces the old \"What we do\" sections."),
 ("03-work.html", "Our work: story reel and videos", "New section, white background. This replaces the empty \"Our Work\" section."),
 ("04-tgc.html", "The Generation Clean case study", "New section, white background."),
 ("05-shop.html", "Shoppable videos", "New section. Set its background colour to <strong>#0b1220</strong>."),
 ("06-paw.html", "PawPal case study", "New section, white background. The case study link is left out until you send me the PawPal page address."),
 ("07-proc.html", "How it works", "New section, white background. This replaces the old \"Our Process\" section."),
 ("08-faq.html", "FAQs", "New section, white background. This replaces the old FAQ section. The same questions and answers are in the schema from step 2, so if you edit one, tell me and I'll update both.")]
for i, (f, t, w) in enumerate(blocks): steps.append((f[3:-5], f"Step {i + 3}", t, w + " Paste into a Code block with <strong>Display Source</strong> turned off.", rd(f), "Paste into a Code block"))
def sec(k, eb, t, where, code, bar):
    extra = ""
    if k == "upload":
        gh = "https://github.com/Amirul-MajorForm/ad-copy/tree/claude/compassionate-albattani-o9megx/motion/social-media-management/videos"
        extra = (f'<p class="where">The files are in your repo: <a href="{gh}" target="_blank" rel="noopener">motion/social-media-management/videos</a> (open each one and use the download button).</p>'
                 '<ul class="dl">' + "".join(f'<li><b>{v}</b><span>{os.path.getsize(os.path.join(HERE, "videos", v)) / 1e6:.1f} MB</span></li>' for v in vids) + "</ul>")
    return f'''<section class="blk" id="{k}"><div class="blk-head"><div><div class="eyebrow">Social media management · {eb}</div><h2>{t}</h2></div>
<button type="button" class="copy" data-target="code-{k}">Copy code</button></div><p class="where">{where}</p>{extra}
<div class="codebox"><div class="codebar"><span>{bar} · {max(1, len(code) // 1024)} KB</span><button type="button" class="expand" data-target="code-{k}" aria-expanded="false">Show all</button></div>
<pre id="code-{k}" tabindex="0">{e(code)}</pre></div></section>'''
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Social Media Management: code blocks</title>
<meta name="claude:search" content="Copy-ready Squarespace code for MajorForm's Social Media Management page: video uploads, page settings, page header code and eight content blocks below the existing hero.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600&family=Space+Grotesk:wght@400;500&display=swap">
<style>
:root{{color-scheme:light;--ink:#0b1220;--text:#3d4350;--muted:#6b7180;--rule:#e3e6ec}}
*{{box-sizing:border-box;min-width:0}} body{{margin:0;background:#f4f6f8;color:var(--text);font:16px/1.55 "Space Grotesk",system-ui,sans-serif;overflow-x:clip}}
header.top{{background:#0b1220;color:#fff;padding:40px 16px 32px}} header.top .in,main{{max-width:1080px;margin:0 auto}}
header.top h1{{margin:0 0 8px;font:600 clamp(30px,4vw,44px)/1.05 "DM Sans",sans-serif;letter-spacing:-.03em}} header.top p{{margin:0 0 6px;max-width:70ch;color:rgba(255,255,255,.8)}}
header.top a{{color:#c6f36d}} main{{padding:24px 16px 80px;display:grid;gap:18px}}
.note{{background:#fff7e6;border:1px solid #f3d9a4;border-radius:14px;padding:14px 18px;font-size:15px}} .note b{{color:#8a5a00}}
.blk{{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:20px;display:grid;gap:14px}}
.blk-head{{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap}} .eyebrow{{font-size:12px;font-weight:500;color:var(--muted)}}
.blk h2{{margin:2px 0 0;font:600 21px/1.2 "DM Sans",sans-serif;color:var(--ink)}} .where{{margin:0;font-size:15px}} code{{background:#f1f3f6;border-radius:4px;padding:1px 5px;font-size:13px}}
.copy{{cursor:pointer;border:0;border-radius:999px;background:#0b1220;color:#fff;font:500 14px "Space Grotesk",sans-serif;padding:11px 18px;min-height:44px}} .copy.done{{background:#c6f36d;color:#0b1220}}
.codebox{{border:1px solid var(--rule);border-radius:12px;overflow:hidden}} .codebar{{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:8px 12px;background:#f7f8fa;font-size:13px;color:var(--muted)}}
.expand{{cursor:pointer;border:1px solid var(--rule);background:#fff;border-radius:999px;padding:6px 12px;font:500 13px "Space Grotesk",sans-serif;color:var(--ink)}}
pre{{margin:0;padding:14px;max-height:180px;overflow:auto;font:12.5px/1.5 ui-monospace,Menlo,monospace;white-space:pre-wrap;word-break:break-all;color:#2a3140;background:#fff}} pre.open{{max-height:none}}
.dl{{list-style:none;margin:0;padding:0;display:grid;gap:6px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}} .dl li{{display:flex;justify-content:space-between;gap:8px;border:1px solid var(--rule);border-radius:10px;padding:8px 12px;font-size:14px}}
.dl b{{color:var(--ink);font-weight:500}} .where a{{color:#2f5bff}} .dl span{{color:var(--muted)}}
.copy:focus-visible,.expand:focus-visible,pre:focus-visible,a:focus-visible{{outline:2px solid #2f5bff;outline-offset:2px}}
</style></head><body>
<header class="top"><div class="in"><h1>Social Media Management: code blocks</h1>
<p>Your hero stays exactly as it is. Everything here goes below it: upload the videos, update the page settings, paste the header code, then add the eight blocks top to bottom, each in its own section. Remove the old sections below the hero as you replace them. Your closing "Talk to our strategists" section can stay.</p>
<p><a href="preview.html">Open the full-page preview</a></p></div></header>
<main><div class="note"><b>Before going live:</b> brand names IM, Taobao, Ripple+ Home and SoundPeats are read from file names, so please confirm them. The PawPal case study link is left out until you send the page address.</div>
{"".join(sec(*s) for s in steps)}</main>
<script>
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{const t=document.getElementById(b.dataset.target).textContent;
try{{await navigator.clipboard.writeText(t)}}catch(_){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}}
b.textContent='Copied';b.classList.add('done');setTimeout(()=>{{b.textContent='Copy code';b.classList.remove('done')}},1800)}}));
document.querySelectorAll('.expand').forEach(b=>b.addEventListener('click',()=>{{const p=document.getElementById(b.dataset.target),o=p.classList.toggle('open');b.textContent=o?'Show less':'Show all';b.setAttribute('aria-expanded',o)}}));
</script></body></html>'''
open(os.path.join(HERE, "code-page.html"), "w").write(html)
print(len(html) // 1024, "KB")
