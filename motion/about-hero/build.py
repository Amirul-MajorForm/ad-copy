"""About page hero: H1, a short intro and the team video, as one Squarespace Code block (no scripts).

Run: python3 build.py -> hero-block.html (paste into a Code block) and preview.html (review only)
The video file is too big for a code block, so it's uploaded to Squarespace once (see VIDEO below) and played from there.
It loops, muted. The poster (first frame) is embedded,
so the hero shows straight away while the video loads.
"""
import base64, os
HERE = os.path.dirname(os.path.abspath(__file__))
VIDEO = "/s/majorform-team-2026.mp4"   # where Squarespace serves the file once uploaded through a link > File
POSTER = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "poster.jpg"), "rb").read()).decode()
STILL = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, "team-still.jpg"), "rb").read()).decode()  # the whole team, for reduced motion

H1 = "The team that keeps asking what else is possible"
LEDE = ("We bring curiosity to the brief and commercial focus to everything that follows. When something works, we look for "
        "ways to take it further. When it doesn’t, we learn quickly and make the next move.")

CSS = """
  .mf-ah { --ink: #233551; --deep: #04202c; --text: #3d4350; --muted: #6b7180; container-type: inline-size;
    font-family: "Space Grotesk", system-ui, sans-serif; color: var(--text); }
  .mf-ah * { box-sizing: border-box; }
  .mf-ah__top { display: grid; gap: 14px 48px; margin-bottom: 28px; }
  @container (min-width: 860px) { .mf-ah__top { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); align-items: end; } }
  .mf-ah__eyebrow { margin: 0 0 10px; font-size: 11px; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--muted); }
  .mf-ah h1 { margin: 0; color: var(--ink); font-family: "DM Sans", "Helvetica Neue", Arial, sans-serif; font-weight: 600;
    font-size: clamp(36px, 5cqi, 60px); line-height: .98; letter-spacing: -.045em; text-transform: none; text-wrap: balance; }
  @container (max-width: 600px) { .mf-ah h1 { letter-spacing: -.035em; line-height: 1.02; } }
  .mf-ah__lede { margin: 0 0 20px; font-size: 18px; line-height: 1.4; max-width: 44ch; text-wrap: pretty; }
  .mf-ah__btns { display: flex; flex-wrap: wrap; gap: 10px; }
  .mf-ah__btn { display: inline-flex; align-items: center; gap: 10px; padding: 12px 20px; border-radius: 999px; font-size: 15px; font-weight: 500;
    text-decoration: none !important; border: 1px solid var(--deep); background: var(--deep); color: #fff !important; transition: background .3s, color .3s, border-color .3s; }
  .mf-ah__btn:hover, .mf-ah__btn:focus-visible { background: #96d1aa; border-color: #96d1aa; color: var(--deep) !important; }
  .mf-ah__btn:active { transform: scale(.97); transition: transform .1s ease-out; }
  .mf-ah__btn--ghost:hover, .mf-ah__btn--ghost:focus-visible { background: #f2f4f6; border-color: rgba(35, 53, 81, .45); color: var(--ink) !important; }
  .mf-ah__btn--ghost { background: none; color: var(--ink) !important; border-color: rgba(35, 53, 81, .3); }
  .mf-ah a:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
  /* the video: full width, rounded, rises in gently on load */
  .mf-ah__video { position: relative; border-radius: 22px; overflow: hidden; aspect-ratio: 16 / 9; background: #e9e8e6 url(%POSTER%) center / cover;
    animation: mf-ah-rise .9s cubic-bezier(.2, .8, .2, 1) both .1s; }
  .mf-ah__video video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  @container (max-width: 600px) { .mf-ah__video { border-radius: 16px; } }
  /* reduced motion: no looping footage, just the whole team as a still */
  @media (prefers-reduced-motion: reduce) { .mf-ah__video { background-image: url(%STILL%); } .mf-ah__video video { display: none; } }
  @keyframes mf-ah-rise { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }
  @media (prefers-reduced-motion: reduce) { .mf-ah__video { animation: none; } .mf-ah__btn:active { transform: none; } }
"""

def build():
    block = (
        "<!-- MajorForm About page hero: H1, intro and the team video. Paste into a Code block at the top of the About page, Display Source off.\n"
        "     No scripts. The video plays from " + VIDEO + ": upload majorform-team-2026.mp4 to Squarespace first (see the steps that came with this code).\n"
        "     It plays on a loop, muted (browsers only autoplay muted video). -->\n"
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600&family=Space+Grotesk:wght@400;500&display=swap">\n'
        f"<style>{CSS.replace('%POSTER%', POSTER).replace('%STILL%', STILL)}</style>\n"
        '<section class="mf-ah" aria-labelledby="mf-ah-title">\n'
        '  <div class="mf-ah__top">\n'
        f'    <div><p class="mf-ah__eyebrow">About MajorForm</p><h1 id="mf-ah-title">{H1}</h1></div>\n'
        f'    <div><p class="mf-ah__lede">{LEDE}</p><div class="mf-ah__btns">'
        '<a class="mf-ah__btn" href="https://www.majorform.co/contact">Talk to our strategists <span aria-hidden="true">&rarr;</span></a>'
        '<a class="mf-ah__btn mf-ah__btn--ghost" href="https://www.majorform.co/our-work">See our work</a></div></div>\n'
        "  </div>\n"
        '  <div class="mf-ah__video">\n'
        f'    <video src="{VIDEO}" autoplay muted loop playsinline preload="auto" disablepictureinpicture aria-label="The MajorForm team walking into frame and posing together"></video>\n'
        "  </div>\n"
        "</section>\n")
    open(os.path.join(HERE, "hero-block.html"), "w").write(block)
    team = team_block()
    open(os.path.join(HERE, "team-block.html"), "w").write(team)
    open(os.path.join(HERE, "team-header.html"), "w").write(SYNC)
    close = close_block()
    open(os.path.join(HERE, "closing-block.html"), "w").write(close)
    block = block + "<div style='height:96px'></div>" + team.replace('src="/s/', 'src="')
    block = block + "<div style='height:96px'></div><section style='margin-inline:calc(50% - 50vw);padding:80px calc(50vw - 50%);background:#2a2829'>" + close + "</section>"
    # preview plays the local file
    prev = block.replace(f'src="{VIDEO}"', 'src="majorform-team-2026.mp4"')
    open(os.path.join(HERE, "preview.html"), "w").write(
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>About Hero</title>"
        "<body style='margin:0;background:#fff'><main style='max-width:1180px;margin:0 auto;padding:56px clamp(16px,4vw,40px)'>" + prev + "</main>" + SYNC)
    print(len(block) // 1024, "KB")

TEAM = [("clarice", "Clarice", "Growth & Strategy", "#96d1aa",
         "Clarice sees the bigger picture and the numbers behind it. She turns audience and channel insights into a clear growth plan, then keeps questioning where the next opportunity might be."),
        ("rachel", "Rachel", "Social Commerce", "#f8b6ba",
         "Rachel keeps the shop side of social moving. Across TikTok Shop, Shopee and livestreams, she connects what customers see with the work behind the scenes that turns interest into orders."),
        ("zai", "Zai", "Performance Marketing", "#ffefae",
         "Zai gets into the details of what’s working across Meta, Google and TikTok. He builds, tests and adjusts campaigns, putting budget behind the opportunities with the strongest potential.")]

TEAM_CSS = """
  .mf-at { --ink: #233551; --deep: #04202c; --text: #3d4350; --muted: #6b7180; container-type: inline-size;
    font-family: "Space Grotesk", system-ui, sans-serif; color: var(--text); }
  .mf-at * { box-sizing: border-box; }
  .mf-at__top { display: grid; gap: 10px 48px; margin-bottom: 26px; }
  @container (min-width: 860px) { .mf-at__top { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); align-items: end; } }
  .mf-at__eyebrow { margin: 0 0 10px; font-size: 11px; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--muted); }
  .mf-at h2 { margin: 0; color: var(--ink); font-family: var(--mf-h2-font, "DM Sans", "Helvetica Neue", Arial, sans-serif); font-weight: var(--mf-h2-weight, 600);
    font-size: var(--mf-h2, clamp(30px, 4cqi, 46px)); line-height: 1.02; letter-spacing: var(--mf-h2-ls, -.035em); text-transform: none; text-wrap: balance; }
  .mf-at__lede { margin: 0; font-size: 17px; line-height: 1.4; max-width: 44ch; text-wrap: pretty; }
  /* three portrait cards; on phones they swipe sideways with the next one peeking in */
  .mf-at__row { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
  @container (max-width: 700px) { .mf-at__row { grid-template-columns: none; grid-auto-flow: column; grid-auto-columns: 74%; gap: 14px;
    overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 8px; scrollbar-width: none; } .mf-at__row::-webkit-scrollbar { display: none; } }
  .mf-at__card { margin: 0; scroll-snap-align: start; }
  .mf-at__clip { position: relative; aspect-ratio: 4 / 5; border-radius: 20px; overflow: hidden; background: #e9e8e6 var(--poster) center / cover;
    transition: transform .5s cubic-bezier(.2, .8, .2, 1), box-shadow .5s; }
  .mf-at__card:hover .mf-at__clip { transform: translateY(-4px); box-shadow: 0 24px 44px -26px rgba(4, 32, 44, .6); }
  .mf-at__clip video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  .mf-at figcaption { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; flex-wrap: wrap; padding: 14px 4px 0; }
  .mf-at__name { font-family: "DM Sans", "Helvetica Neue", Arial, sans-serif; font-size: 22px; font-weight: 600; letter-spacing: -.02em; color: var(--ink); }
  .mf-at__role { font-size: 13px; font-weight: 500; line-height: 1; padding: 7px 11px; border-radius: 999px; background: var(--c); color: var(--deep); white-space: nowrap; }
  .mf-at__card { outline: none; }
  .mf-at__card:focus-visible .mf-at__clip { outline: 2px solid var(--ink); outline-offset: 3px; }
  /* the bio slides open below the name on hover or keyboard focus */
  .mf-at__bio { flex-basis: 100%; display: grid; grid-template-rows: 0fr; transition: grid-template-rows .45s cubic-bezier(.2, .8, .2, 1); }
  .mf-at__bio > span { overflow: hidden; }
  .mf-at__bio > span > span { display: block; margin-top: 10px; padding: 12px 14px; border-radius: 12px; background: color-mix(in srgb, var(--c) 35%, #fff);
    font-size: 14.5px; line-height: 1.38; color: var(--text); opacity: 0; transform: translateY(-8px); transition: opacity .3s, transform .45s cubic-bezier(.2, .8, .2, 1); }
  .mf-at__card:hover .mf-at__bio, .mf-at__card:focus-within .mf-at__bio { grid-template-rows: 1fr; }
  .mf-at__card:hover .mf-at__bio > span > span, .mf-at__card:focus-within .mf-at__bio > span > span { opacity: 1; transform: none; transition-delay: .05s; }
  @media (hover: none) { .mf-at__bio { grid-template-rows: 1fr; } .mf-at__bio > span > span { opacity: 1; transform: none; } }
  /* scroll reveal: cards rise in one after another, the clip settles from a slight zoom (only when the page header script is present) */
  .mf-at-reveal .mf-at__card { opacity: 0; transform: translateY(32px); transition: opacity .7s ease-out, transform .9s cubic-bezier(.2, .8, .2, 1); transition-delay: calc(var(--i) * .14s); }
  .mf-at-reveal .mf-at__card video { transform: scale(1.08); transition: transform 1.2s cubic-bezier(.2, .8, .2, 1); transition-delay: calc(var(--i) * .14s); }
  .mf-at-reveal .mf-at__card.is-in { opacity: 1; transform: none; }
  .mf-at-reveal .mf-at__card.is-in video { transform: none; }
  @media (prefers-reduced-motion: reduce) { .mf-at__clip video { display: none; } .mf-at__clip { transition: none; } .mf-at__card:hover .mf-at__clip { transform: none; }
    .mf-at__bio, .mf-at__bio > span > span { transition: none; } .mf-at-reveal .mf-at__card { opacity: 1; transform: none; transition: none; } }
"""

def team_block():
    cards = ""
    for i, (key, name, role, c, bio) in enumerate(TEAM):
        poster = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(HERE, f"{key}-poster.jpg"), "rb").read()).decode()
        cards += (f'  <figure class="mf-at__card" tabindex="0" style="--i:{i}"><div class="mf-at__clip" style="--poster:url({poster})">'
                  f'<video src="/s/majorform-{key}.mp4" autoplay muted loop playsinline preload="auto" disablepictureinpicture aria-label="{name}, {role}"></video></div>'
                  f'<figcaption><span class="mf-at__name">{name}</span><span class="mf-at__role" style="--c:{c}">{role}</span>'
                  f'<span class="mf-at__bio" style="--c:{c}"><span><span>{bio}</span></span></span></figcaption></figure>\n')
    return ("<!-- MajorForm About page: the team, one looping portrait clip each. Paste into a Code block below the hero, Display Source off. No scripts.\n"
            "     Upload majorform-clarice.mp4, majorform-rachel.mp4 and majorform-zai.mp4 to Squarespace first, the same way as the hero video. -->\n"
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600&family=Space+Grotesk:wght@400;500&display=swap">\n'
            f"<style>{TEAM_CSS}</style>\n"
            '<section class="mf-at" aria-labelledby="mf-at-title">\n'
            '  <div class="mf-at__top"><div><p class="mf-at__eyebrow">Meet the team</p><h2 id="mf-at-title">The Humans Behind the Work</h2></div>'
            '<p class="mf-at__lede">Different specialisms, one desk. These are the people you\'ll actually be working with.</p></div>\n'
            f'  <div class="mf-at__row">\n{cards}  </div>\n</section>\n')

CLOSE_LINKS = [("Performance marketing", "https://www.majorform.co/performance-marketing-majorform-singapore", "#96d1aa"),
               ("Social media content", "https://www.majorform.co/social-media-management-singapore-2026", "#f8b6ba"),
               ("Our work", "https://www.majorform.co/our-work", "#ffefae"),
               ("Playbook for Growth Makers", "https://www.majorform.co/blog-1", "#96d1aa")]

CLOSE_CSS = """
  .mf-ac { --deep: #04202c; container-type: inline-size; font-family: "Space Grotesk", system-ui, sans-serif; color: rgba(255, 255, 255, .78);
    display: grid; justify-items: center; text-align: center; gap: 14px; padding: 8px 0; }
  .mf-ac * { box-sizing: border-box; }
  .mf-ac__eyebrow { margin: 0; font-size: 11px; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: rgba(255, 255, 255, .55); }
  .mf-ac h2 { margin: 0; color: #fff; font-family: var(--mf-h2-font, "DM Sans", "Helvetica Neue", Arial, sans-serif); font-weight: var(--mf-h2-weight, 600);
    font-size: var(--mf-h2, clamp(30px, 4.4cqi, 48px)); line-height: 1.02; letter-spacing: var(--mf-h2-ls, -.035em); text-transform: none; text-wrap: balance; max-width: 18ch; }
  .mf-ac h2 em { font-style: normal; color: #96d1aa; }
  .mf-ac__sub { margin: 0; font-size: 17px; line-height: 1.4; max-width: 44ch; text-wrap: pretty; }
  .mf-ac__btn { margin-top: 6px; display: inline-flex; align-items: center; gap: 10px; padding: 13px 22px; border-radius: 999px; background: #96d1aa; color: var(--deep) !important;
    font-size: 15px; font-weight: 500; text-decoration: none !important; transition: background .3s, transform .1s ease-out; }
  .mf-ac__btn:hover, .mf-ac__btn:focus-visible { background: #fff; }
  .mf-ac__btn:active { transform: scale(.97); }
  .mf-ac__btn span { display: inline-block; transition: transform .25s; }
  .mf-ac__btn:hover span { transform: translateX(4px); }
  .mf-ac__mail { font-size: 14px; color: rgba(255, 255, 255, .7) !important; text-decoration: none !important; border-bottom: 1px solid rgba(255, 255, 255, .3); }
  .mf-ac__mail:hover { color: #fff !important; border-color: #fff; }
  .mf-ac__links { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 18px; padding-top: 22px; border-top: 1px solid rgba(255, 255, 255, .14); width: min(100%, 760px); }
  .mf-ac__links p { width: 100%; margin: 0 0 4px; font-size: 11px; letter-spacing: .16em; text-transform: uppercase; color: rgba(255, 255, 255, .55); }
  .mf-ac__links a { position: relative; overflow: hidden; isolation: isolate; border: 1px solid rgba(255, 255, 255, .3); border-radius: 999px; padding: 8px 14px;
    color: #fff !important; text-decoration: none !important; font-size: 14px; transition: color .3s, border-color .3s; }
  .mf-ac__links a::after { content: ""; position: absolute; inset: 0; z-index: -1; background: var(--c); transform: translateY(102%); transition: transform .35s cubic-bezier(.2, .8, .2, 1); }
  .mf-ac__links a:hover, .mf-ac__links a:focus-visible { color: var(--deep) !important; border-color: var(--c); }
  .mf-ac__links a:hover::after, .mf-ac__links a:focus-visible::after { transform: none; }
  .mf-ac a:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
  @media (prefers-reduced-motion: reduce) { .mf-ac * { transition: none !important; } }
"""

def close_block():
    links = "".join(f'<a href="{u}" style="--c:{c}">{n}</a>' for n, u, c in CLOSE_LINKS)
    return ("<!-- MajorForm About page: closing call to action, above the site footer. Paste into a Code block in the last section of the About page,\n"
            "     Display Source off, and set that section's background to #2a2829 (the footer grey-black). No scripts. -->\n"
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,600&family=Space+Grotesk:wght@400;500&display=swap">\n'
            f"<style>{CLOSE_CSS}</style>\n"
            '<section class="mf-ac" aria-labelledby="mf-ac-title">\n'
            '  <p class="mf-ac__eyebrow">Work with us</p>\n'
            '  <h2 id="mf-ac-title">Got a brief? We\u2019ve got <em>questions.</em></h2>\n'
            '  <p class="mf-ac__sub">Tell us what you\u2019re working towards, and we\u2019ll come back with ideas on what else is possible.</p>\n'
            '  <a class="mf-ac__btn" href="https://www.majorform.co/contact">Talk to our strategists <span aria-hidden="true">&rarr;</span></a>\n'
            '  <a class="mf-ac__mail" href="mailto:contact@majorform.co">or email contact@majorform.co</a>\n'
            f'  <div class="mf-ac__links"><p>Keep exploring</p>{links}</div>\n'
            "</section>\n")

SYNC = """<!-- MajorForm About page: team card reveal and clip sync. Paste into the About page's Page Settings > Advanced > Page Header Code Injection.
     It reveals the team cards as they scroll into view, and keeps the three clips in step: it waits until all three are ready,
     starts them together and restarts them together each time, so they never drift apart.
     (In the page header, not a code block, so the editor shows no "Embedded scripts" box.) -->
<script>
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduce && "IntersectionObserver" in window) document.documentElement.classList.add("mf-at-reveal");
  function reveal() {
    if (reduce || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { threshold: 0.2 });
    [].forEach.call(document.querySelectorAll(".mf-at__card"), function (c) { io.observe(c); });
  }
  function init() {
    reveal();
    var vs = [].slice.call(document.querySelectorAll(".mf-at__clip video"));
    if (vs.length < 2 || reduce) return;
    var ready = 0, ended = 0, started = false;
    function playAll() {
      started = true; ended = 0;
      vs.forEach(function (v) { v.currentTime = 0; var p = v.play(); if (p && p.catch) p.catch(function () {}); });
    }
    vs.forEach(function (v) {
      v.loop = false; v.pause();
      function onReady() { v.removeEventListener("canplaythrough", onReady); if (++ready === vs.length && !started) playAll(); }
      if (v.readyState >= 4) onReady(); else v.addEventListener("canplaythrough", onReady);
      v.addEventListener("ended", function () { if (++ended === vs.length) playAll(); });
    });
    setTimeout(function () { if (!started) playAll(); }, 4000);  // a slow connection never holds them back for long
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
</script>
"""

if __name__ == "__main__":
    build()
