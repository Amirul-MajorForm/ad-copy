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

H1 = "Fewer Decks. More Doing."
LEDE = ("We're a Singapore team that would rather be in your ad account than in another meeting about it. "
        "Strategy, content, media and data sit at the same desk, so good ideas get tested fast and the rest get dropped.")

CSS = """
  .mf-ah { --ink: #233551; --deep: #04202c; --text: #3d4350; --muted: #6b7180; container-type: inline-size;
    font-family: "Space Grotesk", system-ui, sans-serif; color: var(--text); }
  .mf-ah * { box-sizing: border-box; }
  .mf-ah__top { display: grid; gap: 14px 48px; margin-bottom: 28px; }
  @container (min-width: 860px) { .mf-ah__top { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); align-items: end; } }
  .mf-ah__eyebrow { margin: 0 0 10px; font-size: 11px; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--muted); }
  .mf-ah h1 { margin: 0; color: var(--ink); font-family: "DM Sans", "Helvetica Neue", Arial, sans-serif; font-weight: 600;
    font-size: clamp(40px, 6.4cqi, 76px); line-height: .94; letter-spacing: -.045em; text-transform: none; text-wrap: balance; }
  @container (max-width: 600px) { .mf-ah h1 { letter-spacing: -.035em; line-height: 1; } }
  .mf-ah__lede { margin: 0 0 20px; font-size: 18px; line-height: 1.55; max-width: 44ch; text-wrap: pretty; }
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
  /* a small frosted chip on the video: a friendly hello, floating over the footage without hiding it */
  .mf-ah__chip { position: absolute; left: 18px; bottom: 18px; z-index: 1; display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px 9px 11px;
    border-radius: 999px; font-size: 14px; font-weight: 500; letter-spacing: .01em; color: var(--deep);
    background: rgba(255, 255, 255, .62); -webkit-backdrop-filter: blur(16px) saturate(170%); backdrop-filter: blur(16px) saturate(170%);
    border: 1px solid rgba(255, 255, 255, .55); box-shadow: 0 10px 24px -14px rgba(4, 32, 44, .5); animation: mf-ah-rise .7s cubic-bezier(.2, .8, .2, 1) both .9s; }
  .mf-ah__chip i { width: 8px; height: 8px; border-radius: 50%; background: #2fbf71; box-shadow: 0 0 0 4px rgba(47, 191, 113, .18); }
  @container (max-width: 600px) { .mf-ah__chip { left: 10px; bottom: 10px; font-size: 12px; padding: 7px 11px 7px 9px; } }
  @media (prefers-reduced-transparency: reduce) { .mf-ah__chip { background: #fff; -webkit-backdrop-filter: none; backdrop-filter: none; } }
  /* reduced motion: no looping footage, just the whole team as a still */
  @media (prefers-reduced-motion: reduce) { .mf-ah__video { background-image: url(%STILL%); } .mf-ah__video video { display: none; } .mf-ah__chip { animation: none; } }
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
        '    <span class="mf-ah__chip" aria-hidden="true"><i></i>Say hi to the team</span>\n'
        "  </div>\n"
        "</section>\n")
    open(os.path.join(HERE, "hero-block.html"), "w").write(block)
    # preview plays the local file
    prev = block.replace(f'src="{VIDEO}"', 'src="majorform-team-2026.mp4"')
    open(os.path.join(HERE, "preview.html"), "w").write(
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>About Hero</title>"
        "<body style='margin:0;background:#fff'><main style='max-width:1180px;margin:0 auto;padding:56px clamp(16px,4vw,40px)'>" + prev + "</main>")
    print(len(block) // 1024, "KB")

if __name__ == "__main__":
    build()
