"""MajorForm Social Media Management page: Squarespace code blocks.

Run: python3 build.py  ->  blocks/01-strip.html ... 08-faq.html, header.html, page-settings.txt, uploads.txt, preview.html

The page keeps its current hero (pillar dots, "Your Brand, Made for Social."). These blocks go below it.
Each block is self-contained CSS + HTML with no scripts. header.html (Page Header Code Injection) holds the schema,
the H2 size probe and the one script that plays videos, runs the story reel and reveals the service cards.
Without that script every video keeps its normal play controls and everything stays visible.
"""
import base64, json, os
from html import escape as e
from io import BytesIO
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "platform-pages", "assets")
VIDS = os.path.join(HERE, "videos")
OUT = os.path.join(HERE, "blocks")
SITE = "https://www.majorform.co"
URL = SITE + "/social-media-management-singapore-2026"
TGC_URL = SITE + "/our-work/the-generation-clean-attitude-social-media-video-majorform-2026"
PAWPAL_URL = SITE + "/our-work/pawpal-social-media-pet-brand-singapore-2026"

# name -> (brand, what it is). All brand names confirmed.
M = {
    "smm-sunday-bedding": ("Sunday Bedding", "Bedroom reset reel"), "smm-mbold-recap": ("MBold", "Event recap"),
    "smm-mbold-rick": ("MBold", "Member story"), "smm-mbold-shirley": ("MBold", "Member story"),
    "smm-soundpeats": ("SoundPeats", "Creator collab"), "smm-yourpafon": ("Yourpafon", "Fashion film"),
    "smm-urban-company": ("Urban Company", "Short ad"), "smm-im-explainer": ("Ikigai Math", "Explainer"),
    "smm-im-bootcamp": ("Ikigai Math", "Programme promo"), "smm-taobao": ("Taobao", "Creator video"),
    "smm-ripple": ("Ripple+ Home", "Product reel"),
    "smm-pawpal-brand": ("PawPal", "Brand profile"), "smm-pawpal-series": ("PawPal", "Series"), "smm-pawpal-event": ("PawPal", "Event"),
    "smm-dji-mic": ("DJI Mic Mini", "Unboxing and features"), "smm-nobo": ("nobo Soy Milk", "Recipe demo"), "smm-kupaa": ("Kūpaa", "Product demo"),
    "tgc-brand-film": ("The Generation Clean", "Whole home"), "tgc-all-purpose": ("The Generation Clean", "Kitchen and dining"),
    "tgc-floor-cleaner": ("The Generation Clean", "Living room"), "tgc-stain-remover": ("The Generation Clean", "Laundry"),
    "tgc-baby-shampoo": ("The Generation Clean", "Bathtime"), "tgc-personal-care": ("The Generation Clean", "Personal care"),
}
CONFIRM = []  # all brand names confirmed
STRIP = ["smm-sunday-bedding", "smm-mbold-recap", "smm-pawpal-brand", "smm-nobo", "smm-ripple", "tgc-brand-film",
         "smm-yourpafon", "smm-soundpeats", "smm-kupaa", "smm-pawpal-series", "smm-urban-company", "smm-mbold-shirley"]
STORY = ["smm-mbold-recap", "smm-yourpafon", "smm-taobao", "smm-im-bootcamp", "smm-ripple"]
GRID = ["smm-sunday-bedding", "smm-mbold-rick", "smm-soundpeats", "smm-urban-company", "smm-mbold-shirley", "smm-im-explainer", "smm-pawpal-event", "tgc-stain-remover"]
TGC = ["tgc-brand-film", "tgc-all-purpose", "tgc-floor-cleaner", "tgc-stain-remover", "tgc-baby-shampoo", "tgc-personal-care"]
SHOP = [("smm-dji-mic", "dji"), ("smm-nobo", "nobo"), ("smm-kupaa", "kupaa")]
PAW = [("smm-pawpal-brand", "Brand profile"), ("smm-pawpal-series", "Series"), ("smm-pawpal-event", "Event")]

SVC = [("Content strategy", "Content pillars, posting cadence and platform priorities, planned around your goals and audience."),
       ("Content production", "Short-form video, carousels, UGC-style reels and ad creatives, made for the platform they're going on."),
       ("Posting and reporting", "Scheduling, posting and a monthly review, with what we learn fed into the next month's content.")]
PROC = [("Foundation", "Positioning, audience, competitors and goals, then pillars, cadence and your first content calendar."),
        ("Production", "Video, carousels, statics and captions for each platform. You review, we refine, it goes live on schedule."),
        ("Iteration", "Each cycle we look at what worked and why, and feed it into the next round.")]
FAQ = [("Can I order content without committing to a full retainer?", "Yes. You can commission one-off content packs or work with us month to month."),
       ("Do you make short-form video for TikTok and Reels that works as ads?", "Yes. Every video is scripted, shot and edited with the hook, engagement and conversion in mind."),
       ("What's included in a typical package?", "A strategy call, creative brief, content calendar, scripting, production, editing and performance recommendations."),
       ("How do you measure performance?", "Platform analytics such as Meta Ads Manager and TikTok: views, click-through rates, engagement and conversions.")]

SEO_TITLE = "Social Media Management Agency Singapore | MajorForm"
SEO_DESC = ("MajorForm is a Singapore social media management agency: strategy, short-form video, content calendars, "
            "posting and monthly reporting for Instagram and TikTok.")

DARK_HERO = "#17140c"  # the strip sits on the hero's own colour so the two read as one
BAND = "#0b1220"       # the shoppable band, palette A

_cache = {}
def img(path, size, fmt="WEBP", q=60):
    key = (path, size)
    if key not in _cache:
        im = Image.open(path); im.thumbnail((size, size)); buf = BytesIO()
        if fmt == "PNG": im.save(buf, "PNG", optimize=True); mime = "png"
        else: im.convert("RGB").save(buf, "WEBP", quality=q); mime = "webp"
        _cache[key] = f"data:image/{mime};base64," + base64.b64encode(buf.getvalue()).decode()
    return _cache[key]

def poster(n, size=300):
    p = os.path.join(VIDS, n + ".jpg")
    return img(p if os.path.exists(p) else os.path.join(ASSETS, n + ".jpg"), size)

SND = ('<svg viewBox="0 0 24 24" width="12" height="12" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">'
       '<path class="msm-off" d="M11 5 6 9H3v6h3l5 4z" fill="currentColor" stroke="none"/><path class="msm-off" d="m16 9 5 6m0-6-5 6"/>'
       '<path class="msm-on" d="M11 5 6 9H3v6h3l5 4z" fill="currentColor" stroke="none"/><path class="msm-on" d="M15.5 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12"/></svg>')

def src(n, preview): return ("v/" if preview else "/s/") + n + ".mp4"

def vid(n, preview, cls="", label=True, snd=True, extra="", psize=300):
    b, c = M[n]
    return (f'<figure class="msm-v {cls}" tabindex="0"><div class="msm-ph">'
            f'<video src="{src(n, preview)}" poster="{poster(n, psize)}" controls muted loop playsinline preload="none" aria-label="{e(b)}: {e(c)}"></video>'
            + (f'<span class="msm-hov"><b>{e(b)}</b><span>{e(c)}</span></span>' if label else "")
            + (f'<button type="button" class="msm-snd" aria-label="Sound" aria-pressed="false" hidden>{SND}</button>' if snd else "")
            + extra + "</div></figure>")

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,500;9..40,600&family=Space+Grotesk:wght@400;500&display=swap">'
BASE = """
  .msm { --ink: #0b1220; --text: #3d4350; --muted: #6b7180; --rule: rgba(11, 18, 32, .14); --card: #eef1f4; --acc: #2f5bff; --lime: #c6f36d;
    container-type: inline-size; font-family: "Space Grotesk", system-ui, sans-serif; color: var(--text); font-size: 16px; line-height: 1.5; }
  .msm * { box-sizing: border-box; }
  .msm h2, .msm h3, .msm p, .msm ul, .msm ol, .msm li, .msm dl, .msm dd, .msm figure { margin: 0 !important; }
  .msm .msm-h2 { color: var(--ink); font-family: var(--mf-h2-font, "DM Sans", "Helvetica Neue", Arial, sans-serif); font-weight: var(--mf-h2-weight, 600);
    font-size: var(--mf-h2, clamp(28px, 4cqi, 42px)); letter-spacing: var(--mf-h2-ls, -.03em); line-height: 1.05; text-transform: none; text-wrap: balance; }
  .msm .msm-eb { margin-bottom: 8px !important; font-size: 11.5px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }
  .msm .msm-lede { font-size: 16px; line-height: 1.4; max-width: 52ch; text-wrap: pretty; }
  /* heading and intro side by side; the intro starts level with the top of the heading */
  .msm .msm-top { display: grid; gap: 12px 48px; margin-bottom: 24px; }
  @container (min-width: 860px) { .msm .msm-top { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); align-items: start; } .msm .msm-top > .msm-lede { padding-top: 24px; } }
  .msm .msm-lnk { display: inline-block; margin-top: 20px; color: var(--ink) !important; font-weight: 500; text-decoration: none !important; border-bottom: 1px solid currentColor; }
  .msm .msm-lnk:hover { color: var(--acc) !important; }
  .msm a:focus-visible, .msm button:focus-visible, .msm figure:focus-visible { outline: 2px solid var(--acc); outline-offset: 3px; }
  /* videos: 9:16, posters first, played by the header script while on screen */
  .msm .msm-ph { position: relative; aspect-ratio: 9 / 16; border-radius: 16px; overflow: hidden; background: #dfe3e8; }
  .msm .msm-ph video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  .msm .msm-snd { position: absolute; right: 7px; bottom: 7px; z-index: 3; width: 24px; height: 24px; padding: 0; border: 0; border-radius: 50%; display: grid; place-items: center;
    background: rgba(11, 18, 32, .55); color: #fff; cursor: pointer; -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); transition: transform .15s; }
  .msm .msm-snd[hidden] { display: none; }
  .msm .msm-snd::before { content: ""; position: absolute; inset: -9px; }
  .msm .msm-snd:hover { transform: scale(1.08); }
  .msm .msm-snd .msm-on, .msm .msm-snd[aria-pressed="true"] .msm-off { display: none; }
  .msm .msm-snd[aria-pressed="true"] .msm-on { display: inline; }
  .msm .msm-snd[aria-pressed="true"] { background: var(--lime); color: var(--ink); }
  /* brand and description appear on hover, or on tap on phones */
  .msm .msm-hov { position: absolute; left: 7px; top: 7px; max-width: calc(100% - 14px); display: grid; padding: 4px 8px; border-radius: 9px;
    background: rgba(255, 255, 255, .94); font-size: 10.5px; line-height: 1.15; color: var(--text); opacity: 0; transform: translateY(-6px);
    transition: opacity .2s, transform .2s; pointer-events: none; }
  .msm .msm-hov b { font-size: 11.5px; font-weight: 500; color: var(--ink); }
  .msm figure:hover .msm-hov, .msm figure:focus-within .msm-hov { opacity: 1; transform: none; }
  .msm figure { outline: 0; }
  @media (prefers-reduced-motion: reduce) { .msm *, .msm *::before { animation: none !important; transition: none !important; } }
"""

def wrap(name, css, inner, note, bg=None):
    return (f"<!-- MajorForm Social Media Management: {note}\n     Paste into its own Squarespace Code block, with Display Source turned off. No scripts."
            + (f"\n     Set this section's background colour to {bg}." if bg else "") + " -->\n"
            f"{FONTS}\n<style>{BASE}{css}</style>\n<div class=\"msm msm--{name}\">{inner}</div>\n")

# 1. video strip under the hero ------------------------------------------------------------------
STRIP_CSS = """
  .msm--strip { overflow: hidden; -webkit-mask-image: linear-gradient(90deg, transparent, #000 6%, #000 94%, transparent); mask-image: linear-gradient(90deg, transparent, #000 6%, #000 94%, transparent); }
  .msm--strip .msm-track { display: flex; gap: 12px; width: max-content; animation: msm-mq 70s linear infinite; }
  .msm--strip:hover .msm-track { animation-play-state: paused; }
  .msm--strip .msm-v { width: 150px; flex: none; }
  @container (max-width: 600px) { .msm--strip .msm-v { width: 116px; } }
  .msm--strip .msm-ph { background: #2a2720; }
  @keyframes msm-mq { to { transform: translateX(-50%); } }
"""
def b_strip(p):
    one = "".join(vid(n, p, label=False, snd=False, psize=200) for n in STRIP)
    two = one.replace('<figure class="msm-v "', '<figure class="msm-v " aria-hidden="true"').replace('tabindex="0"', 'tabindex="-1"')
    return wrap("strip", STRIP_CSS, f'<div class="msm-track">{one}{two}</div>',
                "a moving strip of videos directly under the hero.", DARK_HERO)

# 2. what we handle -------------------------------------------------------------------------------
HANDLE_CSS = """
  .msm--handle .msm-svcs { display: grid; gap: 14px; }
  @container (min-width: 760px) { .msm--handle .msm-svcs { grid-template-columns: repeat(3, 1fr); } }
  .msm--handle .msm-svc { background: var(--card); border-radius: 18px; padding: 22px; }
  .msm--handle .msm-n { display: inline-block; font: 600 14px "DM Sans", sans-serif; color: var(--acc); }
  .msm--handle h3 { margin: 6px 0 6px !important; font: 600 20px/1.15 "DM Sans", sans-serif; color: var(--ink); letter-spacing: -.01em; text-transform: none; }
  .msm--handle .msm-svc p { font-size: 15px; line-height: 1.45; }
  /* the header script adds msm-js to the page; only then do the cards start hidden and rise in one after another */
  .msm-js .msm--handle .msm-svc { opacity: 0; transform: translateY(24px); transition: opacity .6s cubic-bezier(.2, .7, .2, 1), transform .6s cubic-bezier(.2, .7, .2, 1); }
  .msm-js .msm--handle .msm-n { opacity: 0; transform: scale(.6); transition: opacity .4s .25s, transform .5s .25s cubic-bezier(.3, 1.6, .5, 1); }
  .msm-js .msm--handle .msm-svc.msm-in, .msm-js .msm--handle .msm-svc.msm-in .msm-n { opacity: 1; transform: none; }
  .msm-js .msm--handle .msm-svc:nth-child(2) { transition-delay: .18s; } .msm-js .msm--handle .msm-svc:nth-child(2) .msm-n { transition-delay: .43s; }
  .msm-js .msm--handle .msm-svc:nth-child(3) { transition-delay: .36s; } .msm-js .msm--handle .msm-svc:nth-child(3) .msm-n { transition-delay: .61s; }
  @media (prefers-reduced-motion: reduce) { .msm-js .msm--handle .msm-svc, .msm-js .msm--handle .msm-n { opacity: 1; transform: none; } }
"""
def b_handle(p):
    cards = "".join(f'<article class="msm-svc"><span class="msm-n">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for i, (t, d) in enumerate(SVC))
    return wrap("handle", HANDLE_CSS,
                '<div class="msm-top"><div><p class="msm-eb">What we handle</p><h2 class="msm-h2">Full-service social media management in Singapore</h2></div>'
                '<p class="msm-lede">We plan, film, edit and post social content for consumer brands, service-based businesses and even personal brands.</p></div>'
                f'<div class="msm-svcs">{cards}</div>', "what we handle, three service cards that rise in as you scroll.")

# 3. our work: story reel + grid ------------------------------------------------------------------
WORK_CSS = """
  /* the story spans two columns and two rows, so it is exactly as tall as two rows of the smaller videos */
  .msm--work .msm-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; }
  .msm--work .msm-story { position: relative; grid-column: span 2; aspect-ratio: 9 / 16; border-radius: 18px; overflow: hidden; background: #111; cursor: pointer; }
  @container (min-width: 760px) { .msm--work .msm-grid { grid-template-columns: repeat(6, 1fr); } .msm--work .msm-story { grid-row: span 2; aspect-ratio: auto; } }
  .msm--work .msm-story video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
  .msm--work .msm-story::after { content: ""; position: absolute; inset: 0 0 auto; height: 90px; background: linear-gradient(rgba(0, 0, 0, .45), transparent); pointer-events: none; }
  .msm--work .msm-bars { position: absolute; left: 10px; right: 10px; top: 10px; z-index: 2; display: flex; gap: 4px; }
  .msm--work .msm-bars i { flex: 1; height: 3px; border-radius: 2px; background: rgba(255, 255, 255, .35); overflow: hidden; }
  .msm--work .msm-bars b { display: block; height: 100%; width: 0; background: #fff; }
  .msm--work .msm-shead { position: absolute; left: 12px; right: 12px; top: 22px; z-index: 2; display: flex; gap: 8px; align-items: baseline; color: #fff; font-size: 13px; }
  .msm--work .msm-shead b { font-weight: 500; } .msm--work .msm-shead span { opacity: .8; }
  .msm--work .msm-story .msm-snd { width: 30px; height: 30px; right: 12px; bottom: 12px; }
"""
def b_work(p):
    lst = json.dumps([{"s": src(n, p), "p": poster(n, 300) if i == 0 else "", "b": M[n][0], "c": M[n][1]} for i, n in enumerate(STORY)], ensure_ascii=False)
    n0 = STORY[0]
    story = (f'<div class="msm-story" tabindex="0" role="group" aria-label="Story reel of our videos. Tap the right side for the next video, the left side for the previous one." data-list=\'{e(lst, quote=False)}\'>'
             f'<video src="{src(n0, p)}" poster="{poster(n0, 420)}" controls muted playsinline preload="metadata" aria-label="{e(M[n0][0])}: {e(M[n0][1])}"></video>'
             f'<div class="msm-bars">{"".join("<i><b></b></i>" for _ in STORY)}</div>'
             f'<div class="msm-shead"><b>{e(M[n0][0])}</b><span>{e(M[n0][1])}</span></div>'
             f'<button type="button" class="msm-snd" aria-label="Sound" aria-pressed="false" hidden>{SND}</button></div>')
    return wrap("work", WORK_CSS,
                '<div class="msm-top"><div><p class="msm-eb">Our work</p><h2 class="msm-h2">Social content that tells your story</h2></div>'
                '<p class="msm-lede">Shot and edited in-house for organic posts and paid ads. Tap the story on the left to skip ahead. Hover over any video to see the brand.</p></div>'
                f'<div class="msm-grid">{story}{"".join(vid(n, p) for n in GRID)}</div>', "our work, a story reel beside eight videos.")

# 4. The Generation Clean -------------------------------------------------------------------------
TGC_CSS = """
  .msm--tgc .msm-head { display: grid; gap: 28px; align-items: center; margin-bottom: 28px; }
  @container (min-width: 860px) { .msm--tgc .msm-head { grid-template-columns: 1fr 1fr; } }
  .msm.msm--tgc .msm-lede { margin-top: 16px !important; }
  .msm--tgc .msm-img { border-radius: 20px; overflow: hidden; aspect-ratio: 4 / 3; } .msm--tgc .msm-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .msm--tgc dl { display: flex; flex-wrap: wrap; gap: 28px; margin-top: 24px !important; padding-top: 20px; border-top: 1px solid var(--rule); }
  .msm--tgc dt { margin-bottom: 6px; font-size: 11.5px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); } .msm--tgc dd { color: var(--ink); font-weight: 500; }
  .msm--tgc .msm-rooms { display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 6px; scrollbar-width: thin; }
  .msm--tgc .msm-v { flex: 0 0 calc((100% - 60px) / 6); min-width: 150px; scroll-snap-align: start; }
"""
def b_tgc(p):
    return wrap("tgc", TGC_CSS,
                '<div class="msm-head"><div><p class="msm-eb">Case study · The Generation Clean</p><h2 class="msm-h2">Room by room, for Instagram and Meta ads</h2>'
                '<p class="msm-lede">The Generation Clean curates safe, non-toxic essentials for the home and family. We handled concept, storyboarding, shooting and editing for a series showing each product in the part of the home it\'s made for.</p>'
                '<dl><div><dt>Services</dt><dd>Video production, Meta ads</dd></div><div><dt>Market</dt><dd>Singapore</dd></div><div><dt>Videos</dt><dd>6</dd></div></dl>'
                f'<a class="msm-lnk" href="{TGC_URL}">Read The Generation Clean case study &rarr;</a></div>'
                f'<div class="msm-img"><img src="{img(os.path.join(ASSETS, "tgc-hero.jpg"), 900, q=74)}" alt="The Generation Clean products at home" loading="lazy" width="900" height="675"></div></div>'
                f'<div class="msm-rooms">{"".join(vid(n, p) for n in TGC)}</div>', "The Generation Clean case study, with its six videos.")

# 5. shoppable video ------------------------------------------------------------------------------
SHOP_CSS = """
  .msm.msm--shop .msm-h2 { color: #fff; } .msm.msm--shop .msm-lede { color: #d5d9e2; } .msm.msm--shop .msm-eb { color: var(--lime); }
  .msm--shop .msm-shops { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; max-width: 880px; margin: 0 auto; }
  @container (max-width: 640px) { .msm--shop .msm-shops { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; } .msm--shop .msm-v { flex: 0 0 68%; scroll-snap-align: start; } }
  .msm--shop .msm-ph { border-radius: 22px; box-shadow: 0 18px 40px rgba(0, 0, 0, .35); }
  .msm--shop .msm-snd { bottom: auto; top: 10px; }
  .msm--shop .msm-tag { position: absolute; left: 10px; right: 10px; bottom: 10px; display: flex; align-items: center; gap: 8px; padding: 8px; border-radius: 12px;
    background: rgba(255, 255, 255, .95); font-size: 12px; line-height: 1.2; color: var(--text); }
  .msm--shop .msm-logo { flex: none; width: 64px; height: 32px; display: grid; place-items: center; border-radius: 8px; background: #fff; border: 1px solid var(--rule); }
  .msm--shop .msm-logo img { max-width: 48px; max-height: 20px; display: block; }
  .msm--shop .msm-tag b { display: block; font-size: 12px; font-weight: 500; color: var(--ink); } .msm--shop .msm-tag small { font-size: 11px; color: var(--muted); }
  .msm--shop .msm-tag em { margin-left: auto; padding: 6px 10px; border-radius: 8px; background: var(--acc); color: #fff; font-style: normal; font-weight: 500; }
"""
def b_shop(p):
    cards = ""
    for n, lg in SHOP:
        b, c = M[n]
        tag = (f'<div class="msm-tag"><span class="msm-logo"><img src="{img(os.path.join(ASSETS, "logo-" + lg + ".png"), 120, "PNG")}" alt="{e(b)} logo"></span>'
               f'<span><b>{e(b)}</b><small>{e(c)}</small></span><em aria-hidden="true">Shop</em></div>')
        cards += vid(n, p, label=False, extra=tag, psize=360)
    return wrap("shop", SHOP_CSS,
                '<div class="msm-top"><div><p class="msm-eb">Shoppable video</p><h2 class="msm-h2">Affiliate videos that sell the product</h2></div>'
                '<p class="msm-lede">Short demos that show a product being unboxed, used and enjoyed, made to sit next to a shop link.</p></div>'
                f'<div class="msm-shops">{cards}</div>', "shoppable affiliate videos with brand logos.", BAND)

# 6. PawPal ---------------------------------------------------------------------------------------
PAW_CSS = """
  .msm--paw .msm-g { display: grid; gap: 32px; }
  .msm.msm--paw .msm-lede { margin-top: 16px !important; }
  .msm--paw ol { list-style: none; padding: 0; margin-top: 18px !important; display: grid; gap: 4px; counter-reset: e; }
  .msm--paw ol li { counter-increment: e; display: flex; gap: 12px; align-items: baseline; padding-top: 7px; border-top: 1px solid var(--rule); line-height: 1.3; }
  .msm--paw ol li::before { content: "0" counter(e); font: 600 13px "DM Sans", sans-serif; color: var(--acc); }
  .msm--paw ol b { color: var(--ink); font-weight: 500; } .msm--paw ol span { color: var(--muted); font-size: 14.5px; }
  .msm--paw .msm-vs { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; padding: 14px; border-radius: 24px; background: #e4e9ff; }
  .msm--paw .msm-v:nth-child(1) { transform: rotate(-2deg); } .msm--paw .msm-v:nth-child(2) { position: relative; z-index: 1; } .msm--paw .msm-v:nth-child(3) { transform: rotate(2deg); }
  .msm--paw .msm-kind { position: absolute; left: 7px; top: 7px; padding: 4px 8px; border-radius: 999px; background: rgba(255, 255, 255, .94); color: var(--ink); font-size: 10.5px; line-height: 1; font-weight: 500; }
  /* desktop: the video panel is exactly as tall as the text beside it */
  @container (min-width: 860px) {
    .msm--paw .msm-g { grid-template-columns: 1fr 1.45fr; align-items: stretch; }
    .msm--paw .msm-vs { contain: size; display: flex; justify-content: center; align-items: center; overflow: hidden; }
    .msm--paw .msm-v { height: 100%; aspect-ratio: 9 / 16; flex: 0 1 auto; max-width: calc((100% - 20px) / 3); }
    .msm--paw .msm-v .msm-ph { height: 100%; width: 100%; aspect-ratio: auto; } }
"""
def b_paw(p, g):
    vids = "".join(vid(n, p, label=False, extra=f'<span class="msm-kind">{e(k)}</span>') for n, k in PAW)
    link = (f'<a class="msm-lnk" href="{PAWPAL_URL}">Read the PawPal case study &rarr;</a>' if PAWPAL_URL
            else ('<p class="msm-gap">[needed: PawPal case study link]</p>' if p else ""))
    if not PAWPAL_URL: g.append("PawPal case study page address (the link is left out until then)")
    return wrap("paw", PAW_CSS + "  .msm .msm-gap { margin-top: 16px !important; color: #c2410c; font-weight: 500; }\n",
                '<div class="msm-g"><div><p class="msm-eb">Case study · PawPal</p><h2 class="msm-h2">A brand story, a series and an event, all on one feed</h2>'
                '<p class="msm-lede">For PawPal we made content in three shapes: a brand story about why PawPal started, an episodic series and on-the-ground event coverage.</p>'
                '<ol><li><b>Brand profile</b><span>About PawPal</span></li><li><b>Series</b><span>Rest Paws, episode 1</span></li><li><b>Event</b><span>Cat expo vlog</span></li></ol>'
                f'{link}</div><div class="msm-vs">{vids}</div></div>', "PawPal case study, three videos beside the story.")

# 7. process --------------------------------------------------------------------------------------
PROC_CSS = """
  .msm.msm--proc .msm-h2 { margin-bottom: 24px !important; }
  .msm--proc ol { list-style: none; padding: 0; display: grid; gap: 14px; counter-reset: p; }
  @container (min-width: 760px) { .msm--proc ol { grid-template-columns: repeat(3, 1fr); } }
  .msm--proc li { counter-increment: p; display: grid; gap: 4px; align-content: start; padding-top: 14px; border-top: 2px solid var(--acc); }
  .msm--proc li::before { content: "0" counter(p); font: 600 13px "DM Sans", sans-serif; color: var(--acc); }
  .msm--proc b { font: 600 20px/1.15 "DM Sans", sans-serif; color: var(--ink); } .msm--proc span { font-size: 15px; line-height: 1.45; }
"""
def b_proc(p):
    lis = "".join(f'<li><b>{e(t)}</b><span>{e(d)}</span></li>' for t, d in PROC)
    return wrap("proc", PROC_CSS, f'<p class="msm-eb">How it works</p><h2 class="msm-h2">We are an end-to-end social partner</h2><ol>{lis}</ol>', "how it works, three steps.")

# 8. FAQ ------------------------------------------------------------------------------------------
FAQ_CSS = """
  .msm--faq .msm-fg { display: grid; gap: 24px; }
  @container (min-width: 860px) { .msm--faq .msm-fg { grid-template-columns: .8fr 1.2fr; } }
  .msm--faq details { border-top: 1px solid var(--rule); padding: 14px 0; } .msm--faq details:last-child { border-bottom: 1px solid var(--rule); }
  .msm--faq summary { position: relative; display: block; cursor: pointer; list-style: none; padding-right: 32px; font-weight: 500; color: var(--ink); }
  .msm--faq summary::-webkit-details-marker { display: none; }
      .msm--faq summary::after { content: "+"; position: absolute; right: 4px; top: 0; font-size: 20px; line-height: 1.1; color: var(--acc); transition: transform .2s; } .msm--faq details[open] summary::after { transform: rotate(45deg); }
  .msm--faq details p { margin-top: 8px !important; font-size: 15px; line-height: 1.45; max-width: 60ch; }
"""
def b_faq(p):
    qs = "".join(f'<details{" open" if i == 0 else ""}><summary><span>{e(q)}</span></summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
    return wrap("faq", FAQ_CSS, f'<div class="msm-fg"><div><p class="msm-eb">FAQ</p><h2 class="msm-h2">Social media management questions</h2></div><div>{qs}</div></div>',
                "FAQs (the same text is in the FAQ schema in the page header).")

# header: schema + H2 probe + player --------------------------------------------------------------
JS = r"""<script>
/* MajorForm Social Media Management page.
   Plays each video silently while it is on screen, runs the sound buttons (one video at a time), the story reel and the
   service cards rising in. Without this script the videos keep their normal controls and the cards stay visible. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduce && "IntersectionObserver" in window) document.documentElement.classList.add("msm-js");
  function run() {
    if (reduce || !("IntersectionObserver" in window)) return;
    var vs = [].slice.call(document.querySelectorAll(".msm video"));
    var btns = [].slice.call(document.querySelectorAll(".msm .msm-snd"));
    vs.forEach(function (v) { v.removeAttribute("controls"); v.muted = true; });
    btns.forEach(function (b) {
      b.hidden = false;
      b.addEventListener("click", function (ev) {
        ev.stopPropagation();
        var v = b.parentNode.querySelector("video"), on = v.muted;
        vs.forEach(function (x) { x.muted = true; }); btns.forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        if (on) { v.muted = false; b.setAttribute("aria-pressed", "true"); var pr = v.play(); if (pr) pr.catch(function () {}); }
      });
    });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { var pr = en.target.play(); if (pr) pr.catch(function () {}); } else en.target.pause(); });
    }, { threshold: 0.35 });
    vs.forEach(function (v) { io.observe(v); });
    [].forEach.call(document.querySelectorAll(".msm-story"), function (st) {
      var L = JSON.parse(st.getAttribute("data-list")), v = st.querySelector("video"), bars = st.querySelectorAll(".msm-bars b"),
          hb = st.querySelector(".msm-shead b"), hs = st.querySelector(".msm-shead span"), i = 0, MAX = 8;
      v.loop = false;
      function go(k) {
        i = (k + L.length) % L.length; var s = L[i];
        v.src = s.s; if (s.p) v.poster = s.p; else v.removeAttribute("poster");
        hb.textContent = s.b; hs.textContent = s.c; v.setAttribute("aria-label", s.b + ": " + s.c);
        for (var j = 0; j < bars.length; j++) bars[j].style.width = j < i ? "100%" : "0";
        var pr = v.play(); if (pr) pr.catch(function () {});
      }
      v.addEventListener("timeupdate", function () {
        var d = Math.min(MAX, v.duration || MAX), pc = Math.min(1, v.currentTime / d);
        bars[i].style.width = pc * 100 + "%"; if (pc >= 1) go(i + 1);
      });
      v.addEventListener("ended", function () { go(i + 1); });
      st.addEventListener("click", function (ev) {
        if (ev.target.closest(".msm-snd")) return;
        var r = st.getBoundingClientRect(); go(ev.clientX - r.left < r.width / 3 ? i - 1 : i + 1);
      });
      st.addEventListener("keydown", function (ev) { if (ev.key === "ArrowRight") go(i + 1); if (ev.key === "ArrowLeft") go(i - 1); });
    });
    var rv = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("msm-in"); rv.unobserve(en.target); } });
    }, { threshold: 0.35 });
    [].forEach.call(document.querySelectorAll(".msm--handle .msm-svc"), function (c) { rv.observe(c); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
</script>"""

def header():
    data = [
        {"@context": "https://schema.org", "@type": "Service", "@id": URL + "/#service", "name": "Social media management",
         "serviceType": "Social media management", "url": URL, "provider": {"@id": SITE + "/#organization"},
         "description": "Strategy, content creation and social media management for consumer brands, service-based businesses and personal brands: content pillars and calendars, short-form video, carousels and ad creatives, posting and monthly reporting.",
         "areaServed": {"@type": "Country", "name": "Singapore"},
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Social media management services", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d}} for t, d in SVC]}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Social media management", "item": URL}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "@id": URL + "/#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    probe = open(os.path.join(HERE, "..", "case-cards", "homepage-header.html")).read().split("-->", 1)[1].strip()
    return ("<!-- MajorForm Social Media Management page header. Paste into Page Settings > Advanced > Page Header Code Injection,\n"
            "     below the pillar dots code if that lives here too. Schema (Service, breadcrumbs, FAQs word for word), the script that\n"
            "     matches block headings to your site's H2 size, and the video player. -->\n"
            '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>\n" + probe + "\n" + JS + "\n")

ORDER = [("strip", b_strip), ("handle", b_handle), ("work", b_work), ("tgc", b_tgc), ("shop", b_shop), ("paw", None), ("proc", b_proc), ("faq", b_faq)]

def render(preview):
    gaps, out = [], {}
    for k, f in ORDER:
        out[k] = b_paw(preview, gaps) if k == "paw" else f(preview)
    return out, gaps

def main():
    os.makedirs(OUT, exist_ok=True)
    live, gaps = render(False)
    prev, _ = render(True)
    for i, (k, h) in enumerate(live.items()):
        open(os.path.join(OUT, f"{i + 1:02d}-{k}.html"), "w").write(h)
    open(os.path.join(OUT, "header.html"), "w").write(header())
    open(os.path.join(OUT, "page-settings.txt"), "w").write(
        f"URL slug:        /social-media-management-singapore-2026 (unchanged)\nSEO title:       {SEO_TITLE}\nSEO description: {SEO_DESC}\n"
        "Hero:            keep as it is (H1 \"Your Brand, Made for Social.\")\n")
    new = sorted(n for n in M if n.startswith("smm-")); tgc = sorted(TGC)
    size = lambda n: f"{os.path.getsize(os.path.join(VIDS, n + '.mp4')) / 1e6:.1f} MB"
    open(os.path.join(OUT, "uploads.txt"), "w").write(
        "Upload each file through a link: select text > link > File > upload. Keep the names exactly as below (lowercase).\n"
        "They are then served at /s/<name>.mp4, which is what the blocks point to.\n\n"
        "The Generation Clean (6, still to upload; also used on The Generation Clean case study page):\n"
        + "\n".join(f"{n}.mp4   ({size(n)})" for n in tgc)
        + "\n\nSocial media page (17, already uploaded and live):\n" + "\n".join(f"{n}.mp4   ({size(n)})" for n in new) + "\n")
    # preview: the current hero for context, then the blocks with section colours
    snippet = open(os.path.join(HERE, "..", "pillar-dots", "social-snippet.html")).read().split("-->", 1)[1]
    bands = {"strip": DARK_HERO, "shop": BAND}
    body = "".join(f"<section class='band' style='background:{bands[k]};padding-top:{24 if k == 'strip' else 80}px;padding-bottom:{32 if k == 'strip' else 80}px'>{h}</section>"
                   if k in bands else f"<section class='sec'>{h}</section>" for k, h in prev.items())
    hero = ("<section class='hero'>" + snippet + "<div class='ht'><h1>Your Brand,<br>Made for Social.</h1><p>MajorForm is a Singapore-based social media agency bringing together "
            "strategy, content creation and social media management to help brands build a distinctive, consistent presence across TikTok, Instagram and beyond.</p></div></section>")
    open(os.path.join(OUT, "preview.html"), "w").write(
        "<!doctype html><html lang='en'><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Social media management page preview</title>"
        "<style>body{margin:0;background:#fff;overflow-x:hidden;font-family:'Space Grotesk',sans-serif}.hero{position:relative;min-height:560px;background:#17140c;display:flex;align-items:center;overflow:hidden}"
        ".ht{position:relative;z-index:1;padding:80px max(24px,calc(50% - 560px));max-width:1200px}.ht h1{margin:0 0 20px;color:#fff;font:600 clamp(40px,5.4vw,72px)/.95 'DM Sans',sans-serif;letter-spacing:-.05em}"
        ".ht p{margin:0;color:#f1efe8;font-size:18px;line-height:1.2;max-width:56ch}.band,.sec{padding:80px max(16px,calc(50% - 560px))}.sec+.sec{padding-top:0}"
        "</style><body>" + hero + body + header().split("-->", 1)[1].replace("/s/", "v/") + "</body></html>")
    print("blocks:", {k: f"{len(h) // 1024} KB" for k, h in live.items()}, "| header", len(header()) // 1024, "KB")
    print("still needed:", gaps + ([f"confirm brand names: {', '.join(CONFIRM)}"] if CONFIRM else []) or "nothing")

if __name__ == "__main__":
    main()
