"""Case study pages (majorform.co/our-work/...): one data sheet per case, rendered to Squarespace Code blocks.

Run: python3 build.py [key ...]  -> <key>/01-hero.html ... , <key>/header.html (schema), <key>/page-settings.txt, <key>/preview.html
None in a sheet means "not confirmed yet": the live blocks leave it out, the preview shows an orange placeholder, and build.py lists it.
No scripts in any block, so the Squarespace editor shows their true size. Colours follow the Our Work page (Wada 271),
with each client's own colour behind its product shots.
"""
import base64, html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "platform-pages", "assets")
SITE = "https://www.majorform.co"
CONTACT = SITE + "/contact"
e = html.escape
MINT, POME, TEAL, DEEP, NAVY = "#96d1aa", "#b71f57", "#099197", "#112f2c", "#233551"

CASES = {
  "oatside": {
    "slug": "oatside-digital-marketing-majorform-2026",
    "client": "OATSIDE",
    "brand_colour": "#f3d23c",
    "seo_title": "OATSIDE E-commerce Case Study: Asia Pacific | MajorForm",
    "seo_description": "How MajorForm joined up media and commerce for OATSIDE across Asia Pacific: 3x ROAS on Shopee, +30% ROAS on Google and 18x+ ROAS on Amazon Japan.",
    "eyebrow": "Case study",
    "h1": "OATSIDE: Scaling E-commerce Across Asia Pacific",
    "intro": ("How MajorForm joined up OATSIDE's media and marketplace strategy across eight Asia Pacific markets, "
              "lifting return on ad spend on Shopee, Google and Amazon Japan."),
    # a list shows as pills; (name, url) pills link to that page
    "facts": [("Client", "OATSIDE"), ("Partner since", "2025"),
              ("Markets", ["Singapore", "Philippines", "Malaysia", "Indonesia", "Thailand", "Vietnam", "South Korea", "Japan"]),
              ("Services", [("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("Media consultancy", None)]),
              ("Channels", [("Shopee", None), ("Meta", SITE + "/meta-ads-agency-singapore"), ("Google", SITE + "/google-search-ads-agency-singapore"), ("Amazon Japan", SITE + "/amazon-ads-agency-singapore")])],
    "art": {"base": "oatside-barista-pack.webp", "alt": "OATSIDE Barista Blend oat milk",
            "layers": [("oatside-sticker-blue.webp", 79.59, 15.05, 20.41), ("oatside-sticker-green.webp", 0, 34.8, 23.47)]},
    "callouts": [("CPAS ads", -12, 8), ("Geo-targeting", 62, 56), ("Shopee audiences", -8, 84)],
    "results": [("3\u00d7", "ROAS on Shopee", DEEP), ("+30%", "ROAS year on year on Google", MINT), ("18\u00d7+", "ROAS on Amazon Japan", TEAL)],
    "challenge": ("OATSIDE worked with local agencies and enablers in multiple markets, which led to a decentralised strategy with no "
                  "regional headquarters view of e-commerce performance. They needed a partner to oversee optimisation within and across "
                  "platforms to drive aggressive growth targets."),
    "approach_intro": "Each channel has its own job in the funnel, and each is judged on sales rather than clicks.",
    "approach": [
        ("Shopee CPAS campaign", "#f8b6ba", ["Targeting built on Shopee's first-party audiences", "Restructured campaigns to focus on Meta best practices",
                                             "Focus on key geographies, such as Tier 1 cities"], "3\u00d7 ROAS on Shopee"),
        ("Google", MINT, ["Combination of Search and manual Shopping campaigns", "Focus on the brand and complementary products",
                          "Cleanup of sitelinks and ad copy to follow best practices"], "+30% ROAS year on year"),
        ("Amazon Japan", "#78cdd0", ["Combination of Sponsored Products and Sponsored Display campaigns",
                                     "Automatically targeted Sponsored Products campaigns for two OATSIDE listings",
                                     "Analysis of the Japanese search terms that led to orders"], "18\u00d7+ ROAS on Amazon Japan"),
    ],
    "services": [("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("Meta Ads", SITE + "/meta-ads-agency-singapore"), ("Search Ads", SITE + "/google-search-ads-agency-singapore"),
                 ("Amazon Ads", SITE + "/amazon-ads-agency-singapore")],
    "next": ("Blackmores", "Driving ROI on TikTok Shop with Blackmores", SITE + "/our-work/blackmores-tiktok-livestreaming-majorform-2026"),
  },
  "blackmores": {
    "slug": "blackmores-tiktok-livestreaming-majorform-2026",
    "client": "Blackmores",
    "brand_colour": "#f8b6ba",
    "seo_title": "Blackmores TikTok Shop Case Study: +30% ROI | MajorForm",
    "seo_description": "How MajorForm lifted Blackmores' ROI on TikTok Shop by 30% with restructured GMV Max campaigns, affiliate content and 100+ hours of livestreaming a month.",
    "eyebrow": "Case study",
    "h1": "Blackmores: Driving ROI on TikTok Shop",
    "intro": ("How MajorForm restructured GMV Max campaigns, built out affiliate content and ran 100+ hours of livestreaming "
              "a month to lift Blackmores' return on investment on TikTok Shop."),
    "facts": [("Client", "Blackmores"), ("Partner since", "2025"),
              ("Markets", ["Singapore"]),
              ("Services", [("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("Social commerce", SITE + "/social-commerce-majorform-singapore-2026")]),
              ("Channels", [("TikTok Shop", SITE + "/tiktok-ads-agency-singapore"), ("Shopee", None)])],
    "art": {"base": "blackmores-stage.png", "alt": "Blackmores Fish Oil 1000 and Omega Mini", "stage": True, "width": "min(92%, 420px)",
            "layers": [("blackmores-omega-mini.webp", 14, 26, 30, "bob2", 1), ("blackmores-fish-oil.webp", 40, 3, 40, "bob", 2)]},
    "callouts": [("GMV Max", 2, 14), ("ROI optimisation", 58, 66), ("Creative scaling", 0, 84)],
    "results": [("+30%", "ROI from TikTok GMV Max", POME), ("100+", "Hours of livestreaming every month", MINT), ("+40%", "GMV per livestream hour", DEEP)],
    "challenge": ("Blackmores worked with an overseas agency for livestreaming, which didn't perform well. And although Shopee was a strong "
                  "channel, that performance wasn't translating into sales on TikTok."),
    "approach_intro": "We restructured livestreams to suit the Singapore market, then rolled in affiliates and ads to drive incremental growth.",
    "approach": [
        ("TikTok GMV Max", "#f8b6ba", ["Restructured campaigns to focus on key products", "An ROI-focused approach on Blackmores' key SKUs"], "+30% ROI from GMV Max"),
        ("Affiliate content", MINT, ["Sourcing and managing affiliates", "Content briefs for every affiliate",
                                     "More creative in rotation, to beat creative fatigue"], None),
        ("Livestreaming", "#78cdd0", ["Livestreams restructured to suit the Singapore market", "100+ hours of livestreaming every month",
                                      "10 hosts across TikTok and Shopee"], "+40% GMV per livestream hour"),
    ],
    "services": [("Social commerce", SITE + "/social-commerce-majorform-singapore-2026"), ("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("TikTok Ads", SITE + "/tiktok-ads-agency-singapore")],
    "next": ("Yoga Movement", "Turning searches into class-pack sales for Yoga Movement", SITE + "/our-work/yogamovement-digital-marketing-majorform-2026"),
  },
  "yoga-movement": {
    "slug": "yogamovement-digital-marketing-majorform-2026",
    "client": "Yoga Movement",
    "brand_colour": "#e6c98f",
    "seo_title": "Yoga Movement Case Study: Search, Meta and Hong Kong | MajorForm",
    "seo_description": "How MajorForm grew Yoga Movement's purchase completions from Google Search by 56%, cut cost per lead on Meta by 30% and expanded to Hong Kong.",
    "eyebrow": "Case study",
    "h1": "Yoga Movement: Growing Sales and Leads from Singapore to Hong Kong",
    "intro": ("How MajorForm combined Google Search and Meta lead generation for Yoga Movement, lifting tracked purchase "
              "completions by 56% year on year, then took what worked in Singapore to Hong Kong."),
    "facts": [("Client", "Yoga Movement"), ("Partner since", "2025"),
              ("Markets", ["Singapore", "Hong Kong"]),
              ("Services", [("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("Search Ads", SITE + "/google-search-ads-agency-singapore"), ("Meta Ads", SITE + "/meta-ads-agency-singapore")]),
              ("Channels", [("Google Search", SITE + "/google-search-ads-agency-singapore"), ("Meta", SITE + "/meta-ads-agency-singapore")])],
    "art": {"base": "yoga-movement-app.webp", "alt": "The Yoga Movement app on two phones", "anchor": "bottom", "width": "min(88%, 440px)", "layers": []},
    "callouts": [("Google Search", 48, 6), ("Meta lead gen", 62, 40), ("Hong Kong", -4, 70)],
    "results": [("+56%", "Tracked purchase completions from Google Search", "#b9c6ad"), ("\u221230%", "Cost per lead on Meta", "#e0c08a"),
                ("2", "Markets, with Hong Kong added to Singapore", "#3e4a3d")],
    "results_note": "Purchase completions from Google Search rose 56% year over year on 4% more media spend, comparing August to October 2026 with the same months of 2025.",
    "challenge": "Turn more searches for Yoga Movement and its studios into class-pack purchases while keeping media spend steady.",
    "approach_intro": "Search captured people already looking, Meta brought in new leads, and what worked in Singapore went to Hong Kong.",
    "approach": [
        ("Google Search", "#e6c98f", ["Branded, studio-location and generic searches in separate campaigns",
                                      "Studio-specific ad copy and starter-pack offers"], "+56% purchase completions from Search"),
        ("Meta lead gen", "#b9c6ad", ["A combination of lead and traffic campaigns",
                                 "Persona-based offers to drive cost per lead down"], "\u221230% cost per lead"),
        ("Hong Kong expansion", "#cdbfae", ["Replicated the successful Singapore performance template in Hong Kong",
                                            "Used and tested Chinese-language creatives"], None),
    ],
    "services": [("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("Search Ads", SITE + "/google-search-ads-agency-singapore"), ("Meta Ads", SITE + "/meta-ads-agency-singapore")],
    "next": ("Flexar", "Driving app installs for Flexar in Singapore", SITE + "/our-work/flexar-app-install-digital-marketing-singapore-2026"),
  },
  "flexar": {
    "slug": "flexar-app-install-digital-marketing-singapore-2026",
    "client": "Flexar",
    "brand_colour": "#afd472",
    "seo_title": "Flexar App Install Case Study: 34K+ Installs | MajorForm",
    "seo_description": "How MajorForm drove 34K+ installs for Flexar's car-sharing app in 4 months on Google and TikTok, with cost per install 44% below forecast.",
    "eyebrow": "Case study",
    "h1": "Flexar: Driving 34K+ App Installs in Singapore",
    "intro": ("How MajorForm ran Google App Campaigns and TikTok for Flexar's relaunched car-sharing app, reaching 34K+ installs "
              "in 4 months at a cost per install 44% below forecast."),
    "facts": [("Client", "Flexar"), ("Partner since", "2026"),
              ("Markets", ["Singapore"]),
              ("Services", [("App install ads", SITE + "/app-install-ads-agency-singapore"), ("Performance marketing", SITE + "/performance-marketing-majorform-singapore")]),
              ("Channels", [("Google App Campaigns", SITE + "/app-install-ads-agency-singapore"), ("TikTok", SITE + "/tiktok-ads-agency-singapore")])],
    "art": {"base": "flexar-app.webp", "alt": "The Flexar car-sharing app showing nearby cars on a map", "anchor": "bottom", "width": "min(70%, 320px)", "layers": []},
    "callouts": [("Google App Campaigns", 50, 16), ("TikTok App Promotion", -14, 58), ("AppsFlyer", 60, 80)],
    "results": [("34K+", "App installs across Android and iOS", DEEP), ("\u221244%", "Cost per install against forecast", "#afd472"),
                ("4", "Months to reach 34K+ installs", MINT)],
    "challenge": ("BlueCarSG had rebranded as Flexar and wanted to re-engage existing users and reach incremental new users to "
                  "download its app. While our partner, Amplify, created the content, we amplified those creatives to drive performance for Flexar."),
    "approach_intro": "Separate campaigns for each platform and each app store, with AppsFlyer deciding where the budget went.",
    "approach": [
        ("Google App Campaigns", "#afd472", ["Dedicated Android and iOS acquisition campaigns",
                                             "Ads that showed how car-sharing fits into everyday trips"], None),
        ("TikTok App Promotion", MINT, ["Dedicated Android and iOS acquisition campaigns",
                                             "Testing ads built around everyday trips"], None),
        ("Measurement", "#6fbf9b", ["AppsFlyer as the source of truth for performance",
                                    "Budget moved and campaigns optimised based on AppsFlyer data"], "\u221244% cost per install against forecast"),
    ],
    "services": [("App install ads", SITE + "/app-install-ads-agency-singapore"), ("Performance marketing", SITE + "/performance-marketing-majorform-singapore"), ("TikTok Ads", SITE + "/tiktok-ads-agency-singapore")],
    "next": ("The Generation Clean", "Video content for every room with The Generation Clean", SITE + "/our-work/the-generation-clean-attitude-social-media-video-majorform-2026"),
  },
  "the-generation-clean": {
    "slug": "the-generation-clean-attitude-social-media-video-majorform-2026",
    "client": "The Generation Clean",
    "brand_colour": "#9c9ea3",
    "seo_title": "The Generation Clean Video Content Case Study | MajorForm",
    "seo_description": "How MajorForm concepted, storyboarded, shot and edited a series of videos for The Generation Clean, made for Instagram and Meta ads in Singapore.",
    "eyebrow": "Case study",
    "h1": "The Generation Clean: Video Content for Every Room of the Home",
    "intro": ("How MajorForm planned, shot and edited a series of short videos showing The Generation Clean's safe, non-toxic "
              "essentials at work around the home, for Instagram and Meta ads."),
    "facts": [("Client", "The Generation Clean"), ("Partner since", "2026"),
              ("Markets", ["Singapore"]),
              ("Services", ["Video production", ("Meta Ads", SITE + "/meta-ads-agency-singapore")]),
              ("Channels", ["Instagram", ("Meta ads", SITE + "/meta-ads-agency-singapore")])],
    "art": {"base": "tgc-hero.jpg", "alt": "Laundry detergent, dishwashing liquid and all-purpose cleaner from The Generation Clean's range", "cover": True, "layers": []},
    "callouts": [("Brand film", 6, 8), ("Room by room", 60, 22), ("Meta ads", 6, 60)],
    "results": [],
    "videos_title": ("Six videos, room by room", "A brand film for the whole home, then one video for each part of it. Tap the speaker on any video for sound."),
    "videos": [("tgc-brand-film", "Whole home", "Brand film"), ("tgc-all-purpose", "Kitchen and dining", "All-purpose cleaner"),
               ("tgc-floor-cleaner", "Living room", "Floor cleaner"), ("tgc-stain-remover", "Laundry", "Stain remover"),
               ("tgc-baby-shampoo", "Bathtime", "Baby shampoo"), ("tgc-personal-care", "Personal care", "Skin and body care")],
    "challenge": ("The Generation Clean curates safe, non-toxic essentials for the home and family. They wanted a series of videos "
                  "showing different products in use in different parts of the home."),
    "approach_title": "From concept to final cut",
    "approach_intro": "We handled the whole production, from the first idea to ads in the feed.",
    "approach": [
        ("Concept and storyboards", "#e8dccb", ["A series built around the rooms of the home", "A storyboard for each product in use"], None),
        ("Shoot and edit", "#c9d4c0", ["Each product filmed in the room it's made for", "Edited in 9:16 for Instagram and Meta"], None),
        ("Instagram and Meta ads", "#d9c3b0", ["Posted on The Generation Clean's Instagram", "Run as Meta ads"], None),
    ],
    "close_html": '<h2 class="mcs-h2">Want content like <em>this?</em></h2><p>Tell us what you want people to see, and we\u2019ll show you how we\u2019d film it.</p>',
    "services": [("Meta Ads", SITE + "/meta-ads-agency-singapore")],
    "next": ("OATSIDE", "Scaling e-commerce across Asia Pacific with OATSIDE", SITE + "/our-work/oatside-digital-marketing-majorform-2026"),
  },
}

_cache = {}
def img(name, size=700):
    key = (name, size)
    if key not in _cache:
        from io import BytesIO
        from PIL import Image
        im = Image.open(os.path.join(ASSETS, name)); im.thumbnail((size, size)); buf = BytesIO(); im.save(buf, "WEBP", quality=85 if size > 400 else 72)
        _cache[key] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    return _cache[key]

def count_attrs(v):
    """Split a figure like +30% or 18x+ into the number and the text around it, for the count-up in the page header."""
    import re
    m = re.match(r"^(\D*?)(\d+(?:\.\d+)?)(.*)$", v)
    if not m: return ""
    pre, num, suf = m.groups()
    dec = len(num.split(".")[1]) if "." in num else 0
    return f' data-n="{num}" data-d="{dec}" data-pre="{e(pre)}" data-suf="{e(suf)}"'

COUNT_JS = """<script>
/* Results tiles: each number counts up from zero the first time its tile scrolls into view. Without this script the final numbers simply show. */
(function () {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
  function run() {
    var els = [].slice.call(document.querySelectorAll(".mcs-stat b[data-n]"));
    if (!els.length) return;
    function show(el, x) { el.textContent = el.dataset.pre + x.toFixed(+el.dataset.d) + el.dataset.suf; }
    els.forEach(function (el) { show(el, 0); });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        var el = en.target, to = parseFloat(el.dataset.n), delay = els.indexOf(el) * 150, dur = 1400;
        setTimeout(function () {
          var t0 = performance.now();
          (function tick(now) {
            var k = Math.min(1, (now - t0) / dur), ease = 1 - Math.pow(1 - k, 3);
            show(el, to * ease);
            if (k < 1) requestAnimationFrame(tick);
          })(t0);
        }, delay);
      });
    }, { threshold: 0.5 });
    els.forEach(function (el) { io.observe(el); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
</script>"""

class Gaps:
    def __init__(self, preview): self.preview, self.missing = preview, []
    def ok(self, v, what):
        if v is None: self.missing.append(what); return False
        return True
    def ph(self, what): return f'<span class="mcs-gap">[needed: {e(what)}]</span>' if self.preview else ""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,500;9..40,600&family=Space+Grotesk:wght@400;500&display=swap">'
BASE = """
  .mcs { --ink: #233551; --text: #3d4350; --muted: #6b7180; --rule: rgba(35, 53, 81, .16); --deep: #112f2c; --mint: #96d1aa;
    container-type: inline-size; font-family: "Space Grotesk", system-ui, sans-serif; color: var(--text); font-size: 16px; line-height: 1.5; }
  .mcs * { box-sizing: border-box; }
  .mcs h1, .mcs h2, .mcs h3, .mcs p, .mcs ul, .mcs dl, .mcs dd, .mcs figure, .mcs blockquote { margin: 0; }
  .mcs .mcs-h2 { color: var(--ink); font-family: var(--mf-h2-font, "DM Sans", "Helvetica Neue", Arial, sans-serif); font-weight: var(--mf-h2-weight, 600);
    font-size: var(--mf-h2, clamp(30px, 4cqi, 44px)); letter-spacing: var(--mf-h2-ls, -.03em); line-height: 1.04; text-transform: none; text-wrap: balance; }
  .mcs .mcs-eyebrow { margin-bottom: 10px; font-size: 11px; font-weight: 500; letter-spacing: .16em; text-transform: uppercase; color: var(--muted); }
  .mcs .mcs-top { display: grid; gap: 12px 48px; margin-bottom: 26px; }
  @container (min-width: 860px) { .mcs .mcs-top { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); align-items: end; } }
  .mcs .mcs-lede { font-size: 17px; line-height: 1.45; max-width: 46ch; text-wrap: pretty; }
  .mcs .mcs-btn { display: inline-flex; align-items: center; gap: 10px; padding: 12px 20px; border-radius: 999px; background: var(--deep); color: #fff !important;
    font-size: 15px; font-weight: 500; text-decoration: none !important; border: 1px solid var(--deep); transition: background .3s, color .3s, border-color .3s, transform .1s; }
  .mcs .mcs-btn:hover, .mcs .mcs-btn:focus-visible { background: var(--mint); border-color: var(--mint); color: var(--deep) !important; }
  .mcs .mcs-btn:active { transform: scale(.97); }
  .mcs a:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
  .mcs .mcs-gap { color: #c2410c; font-weight: 500; }
  @media (prefers-reduced-motion: reduce) { .mcs * { animation: none !important; transition: none !important; } }
"""

def wrap(name, css, inner, note, dark=None):
    return (f"<!-- MajorForm case study: {note}\n     Paste into its own Squarespace Code block, with Display Source turned off. No scripts."
            + (f"\n     Set this section's background to {dark}." if dark else "") + " -->\n"
            f"{FONTS}\n<style>{BASE}{css}</style>\n<div class=\"mcs mcs--{name}\">{inner}</div>\n")

HERO_CSS = """
  /* three pieces: text, facts and the product. Desktop: text above facts on the left, product beside both. Phones: text, then product, then facts */
  .mcs--hero .mcs-in { display: grid; gap: 28px; grid-template-areas: "txt" "stage" "facts"; }
  .mcs--hero .mcs-in > div:first-child { grid-area: txt; } .mcs--hero .mcs-in > dl { grid-area: facts; } .mcs--hero .mcs-stage { grid-area: stage; }
  /* the product panel stretches to the full height of the text beside it, so the two columns start and end together */
  @container (min-width: 900px) { .mcs--hero .mcs-in { grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); grid-template-areas: "txt stage" "facts stage";
    grid-template-rows: auto 1fr; align-items: start; gap: 0 56px; } .mcs.mcs--hero .mcs-in > dl { margin-top: 32px !important; }
    .mcs--hero .mcs-stage { align-self: stretch; height: 100%; min-height: 0; } }
  .mcs--hero .mcs-crumbs { display: flex; flex-wrap: wrap; gap: 6px; font-size: 13px; color: var(--muted); }
  .mcs--hero .mcs-crumbs a { color: var(--ink); text-decoration: none; border-bottom: 1px solid var(--rule); }
  .mcs--hero h1 { margin: 14px 0 16px; color: var(--ink); font-family: "DM Sans", "Helvetica Neue", Arial, sans-serif; font-weight: 600;
    font-size: clamp(36px, 4.8cqi, 58px); line-height: .98; letter-spacing: -.045em; text-transform: none; text-wrap: balance; }
  .mcs--hero .mcs-lede { font-size: 18px; }
  /* one spacing scale for the hero, set firmly so the site's own heading, paragraph and list margins can't change it:
     breadcrumb 20 headline 16 intro 32 facts (24 above the first row, 20 between rows, 8 under each label) */
  .mcs.mcs--hero .mcs-in > div:first-child > * { margin: 0 !important; }
  .mcs.mcs--hero .mcs-in > div:first-child > h1 { margin-top: 20px !important; }
  .mcs.mcs--hero .mcs-in > div:first-child > .mcs-lede { margin-top: 16px !important; }
  .mcs.mcs--hero dl, .mcs.mcs--hero dt, .mcs.mcs--hero dd, .mcs.mcs--hero .mcs-pills, .mcs.mcs--hero .mcs-pills li { margin: 0 !important; }
  .mcs.mcs--hero dl { padding-top: 24px; row-gap: 20px; }
  .mcs.mcs--hero dt { margin-bottom: 8px !important; line-height: 1.2; }
  .mcs--hero dl { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 14px 20px; padding-top: 20px; border-top: 1px solid var(--rule); }
  .mcs--hero dt { font-size: 11px; font-weight: 500; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); margin-bottom: 4px; }
  .mcs--hero dd { font-size: 15px; color: var(--ink); line-height: 1.35; }
  .mcs--hero .mcs-wide { grid-column: 1 / -1; }
  .mcs--hero .mcs-pills { list-style: none; padding: 0; display: flex; flex-wrap: wrap; gap: 6px; }
  .mcs--hero .mcs-pills span, .mcs--hero .mcs-pills a { display: inline-flex; align-items: center; gap: 4px; padding: 6px 12px; border-radius: 999px; font-size: 13.5px; line-height: 1.1;
    border: 1px solid var(--rule); color: var(--ink); background: #fff; text-decoration: none !important; }
  .mcs--hero .mcs-pills a { border-color: rgba(17, 47, 44, .35); background: color-mix(in srgb, var(--mint) 22%, #fff); transition: background .25s, border-color .25s; }
  .mcs--hero .mcs-pills a span { padding: 0; border: 0; background: none; font-size: 12px; transition: transform .25s; }
  .mcs--hero .mcs-pills a:hover, .mcs--hero .mcs-pills a:focus-visible { background: var(--mint); border-color: var(--mint); }
  .mcs--hero .mcs-pills a:hover span { transform: translateX(3px); }
  /* the product floats on the client's colour, with callouts popping up in turn */
  .mcs--hero .mcs-stage { position: relative; background: var(--bg); border-radius: 24px; min-height: 420px; display: grid; place-items: center; padding: 40px 28px; overflow: hidden; }
  .mcs--hero .mcs-art { position: relative; width: min(60%, 300px); line-height: 0; }
  .mcs--hero .mcs-art > img { width: 100%; height: auto; animation: mcs-float 5s ease-in-out infinite alternate; }
  .mcs--hero .mcs-layer { position: absolute; height: auto; }
  .mcs--hero .mcs-layer--wob { animation: mcs-wob 3.8s ease-in-out infinite alternate; }
  .mcs--hero .mcs-layer--wob:nth-of-type(2) { animation-duration: 4.4s; animation-direction: alternate-reverse; }
  /* products set on an empty canvas bob gently instead of wobbling */
  .mcs--hero .mcs-art--stage > img:first-child { opacity: 0; animation: none; }
  .mcs--hero .mcs-layer--bob { animation: mcs-bob 4.4s ease-in-out infinite alternate; }
  .mcs--hero .mcs-layer--bob2 { animation: mcs-bob 5s ease-in-out infinite alternate-reverse; }
  .mcs--hero .mcs-stage--bottom { place-items: end center; padding-bottom: 0; }
  /* a photo that fills the whole panel */
  .mcs--hero .mcs-stage--cover { padding: 0; }
  .mcs--hero .mcs-stage--cover .mcs-art { position: absolute; inset: 0; width: 100%; height: 100%; }
  .mcs--hero .mcs-stage--cover .mcs-art > img:first-child { width: 100%; height: 100%; object-fit: cover; object-position: center; animation: none; }
  @container (max-width: 600px) { .mcs--hero .mcs-stage--cover { height: 360px; } }
  .mcs--hero .mcs-stage--bottom .mcs-art > img:first-child { animation: none; transition: transform .6s cubic-bezier(.2, .8, .2, 1); transform-origin: bottom center; }
  .mcs--hero .mcs-stage--bottom:hover .mcs-art > img:first-child { transform: translateY(-6px) scale(1.02); }
  @keyframes mcs-bob { from { transform: translateY(-6px) rotate(-1deg); } to { transform: translateY(8px) rotate(1deg); } }
  .mcs--hero .mcs-co { position: absolute; z-index: 2; display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; line-height: 1; font-size: 13px; font-weight: 500;
    padding: 8px 13px; border-radius: 999px; background: var(--cb); color: var(--cf); box-shadow: 0 8px 20px -10px rgba(4, 32, 44, .55);
    opacity: 0; animation: mcs-pop 7.8s cubic-bezier(.2, .8, .2, 1) infinite both; }
  .mcs--hero .mcs-co::before { content: ""; width: 6px; height: 6px; border-radius: 50%; background: currentColor; opacity: .7; }
  @keyframes mcs-float { from { transform: translateY(-6px) rotate(-1.5deg); } to { transform: translateY(8px) rotate(1.5deg); } }
  @keyframes mcs-wob { from { transform: rotate(-8deg) translateY(-3px); } to { transform: rotate(8deg) translateY(4px); } }
  @keyframes mcs-pop { 0%, 4% { opacity: 0; transform: translateY(8px) scale(.8); } 9%, 34% { opacity: 1; transform: none; } 40%, 100% { opacity: 0; transform: translateY(-6px) scale(.95); } }
  /* phones: smaller headline, a shorter product panel, and each group of pills in one row that swipes sideways */
  @container (max-width: 600px) {
    .mcs--hero h1 { font-size: 34px; line-height: 1.02; }
    .mcs--hero .mcs-lede { font-size: 16px; margin-bottom: 0; }
    .mcs--hero .mcs-stage { min-height: 0; height: 280px; padding: 20px; border-radius: 18px; }
    .mcs--hero .mcs-art { width: min(44%, 170px); } .mcs--hero .mcs-art--stage { width: min(76%, 300px) !important; }
    .mcs--hero .mcs-co { font-size: 11px; padding: 6px 10px; }
    .mcs--hero dl { grid-template-columns: 1fr 1fr; column-gap: 16px; }
    .mcs--hero dd { font-size: 14px; }
    .mcs--hero .mcs-pills { flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; margin-right: -16px; padding-right: 16px;
      -webkit-mask-image: linear-gradient(90deg, #000 85%, transparent); mask-image: linear-gradient(90deg, #000 85%, transparent); }
    .mcs--hero .mcs-pills::-webkit-scrollbar { display: none; }
    .mcs--hero .mcs-pills li { flex: none; }
    .mcs--hero .mcs-pills span, .mcs--hero .mcs-pills a { font-size: 13px; padding: 5px 10px; }
  }
  @media (prefers-reduced-motion: reduce) { .mcs--hero .mcs-co { opacity: 1; } }
"""
RES_CSS = """
  .mcs--results .mcs-grid { display: grid; gap: 10px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); }
  .mcs--results .mcs-stat { border-radius: 10px; padding: 22px; min-height: 180px; display: grid; align-content: end; gap: 6px; background: var(--bg); color: var(--fg);
    transition: transform .35s cubic-bezier(.2, .8, .2, 1); }
  .mcs--results .mcs-stat:hover { transform: translateY(-4px); }
  .mcs--results .mcs-stat b { font: 600 clamp(44px, 5.4cqi, 64px)/.92 "DM Sans", sans-serif; letter-spacing: -.045em; }
  .mcs--results .mcs-stat span { font-size: 14px; font-weight: 500; line-height: 1.3; }
  .mcs.mcs--results .mcs-note { margin-top: 12px; font-size: 13.5px; line-height: 1.45; color: var(--muted); max-width: 80ch; }
"""
SND_SVG = ('<svg viewBox="0 0 24 24" width="13" height="13" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M11 5 6 9H3v6h3l5 4z" fill="currentColor" stroke="none"/><path class="mcs-off" d="m16 9 5 6m0-6-5 6"/><path class="mcs-on" d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>')

VID_CSS = """
  .mcs--videos .mcs-reel { display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 12px; margin-right: calc(-1 * var(--edge, 0px));
    scrollbar-width: thin; scrollbar-color: var(--rule) transparent; -webkit-overflow-scrolling: touch; }
  /* about five and a half videos show on desktop, so the last one peeks in and says "swipe" */
  .mcs--videos .mcs-vid { flex: 0 0 calc((100% - 5 * 14px) / 5.4); min-width: 150px; margin: 0; scroll-snap-align: start; }
  @container (max-width: 600px) { .mcs--videos .mcs-vid { flex-basis: 62%; } }
  .mcs--videos .mcs-ph { position: relative; aspect-ratio: 9 / 16; border-radius: 18px; overflow: hidden; background: #e9e4dc; }
  .mcs--videos video { display: block; width: 100%; height: 100%; object-fit: cover; }
  .mcs--videos .mcs-chip { position: absolute; left: 10px; top: 10px; padding: 4px 10px; border-radius: 999px; background: rgba(255, 255, 255, .92);
    color: var(--ink); font-size: 12px; font-weight: 500; line-height: 1.3; pointer-events: none; }
  /* a small sound button; its tap area is larger than it looks */
  .mcs.mcs--videos .mcs-snd { position: absolute; right: 8px; bottom: 8px; width: 26px; height: 26px; padding: 0; margin: 0; border: 0; border-radius: 50%;
    display: grid; place-items: center; background: rgba(4, 32, 44, .5); color: #fff; cursor: pointer; backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px); transition: background .2s, transform .2s; }
  .mcs.mcs--videos .mcs-snd[hidden] { display: none; }
  .mcs--videos .mcs-snd::before { content: ""; position: absolute; inset: -9px; }
  .mcs--videos .mcs-snd:hover { background: rgba(4, 32, 44, .8); transform: scale(1.08); }
  .mcs--videos .mcs-snd:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .mcs--videos .mcs-snd .mcs-on, .mcs--videos .mcs-snd[aria-pressed="true"] .mcs-off { display: none; }
  .mcs--videos .mcs-snd[aria-pressed="true"] .mcs-on { display: inline; }
  .mcs--videos figcaption { margin-top: 8px; font-size: 14px; font-weight: 500; color: var(--ink); }
"""

VIDEO_JS = """<script>
/* Case study videos: each plays silently while it is on screen and pauses when it leaves. The small button turns on sound for one video at a time.
   Without this script, or for visitors who turn off motion, the videos keep their normal play controls. */
(function () {
  function run() {
    var vs = [].slice.call(document.querySelectorAll(".mcs-vid video"));
    if (!vs.length || window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) return;
    vs.forEach(function (v) {
      var b = v.parentNode.querySelector(".mcs-snd");
      v.removeAttribute("controls"); b.hidden = false;
      b.addEventListener("click", function () {
        var on = v.muted;
        vs.forEach(function (x) { x.muted = true; x.parentNode.querySelector(".mcs-snd").setAttribute("aria-pressed", "false"); });
        if (on) { v.muted = false; v.play(); b.setAttribute("aria-pressed", "true"); }
      });
    });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { var p = en.target.play(); if (p) p.catch(function () {}); } else en.target.pause(); });
    }, { threshold: 0.6 });
    vs.forEach(function (v) { io.observe(v); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
</script>"""

STORY_CSS = """
  .mcs--story .mcs-challenge { display: grid; gap: 12px 48px; padding-bottom: 44px; margin-bottom: 44px; border-bottom: 1px solid var(--rule); }
  @container (min-width: 860px) { .mcs--story .mcs-challenge { grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); } }
  .mcs--story .mcs-challenge > p { font-size: 17px; line-height: 1.45; max-width: 46ch; text-wrap: pretty; }
  .mcs--story .mcs-cards { display: grid; gap: 14px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 250px), 1fr)); }
  .mcs--story .mcs-card { border-radius: 18px; background: #fff; border: 1px solid var(--rule); overflow: hidden; display: flex; flex-direction: column; padding-bottom: 20px;
    transition: transform .35s cubic-bezier(.2, .8, .2, 1), box-shadow .35s; }
  .mcs--story .mcs-card:hover { transform: translateY(-4px); box-shadow: 0 18px 36px -20px rgba(17, 47, 44, .4); }
  .mcs--story .mcs-card h3 { padding: 16px 20px; background: var(--c); color: var(--deep); font: 600 20px/1.1 "DM Sans", sans-serif; letter-spacing: -.02em; text-transform: none; }
  .mcs.mcs--story .mcs-card ul { list-style: none; margin: 0; padding: 16px 20px 0; display: grid; gap: 10px; align-content: start; flex: 1; }
  .mcs.mcs--story .mcs-card li { margin: 0; }
  .mcs--story .mcs-card li { position: relative; padding-left: 18px; font-size: 15px; line-height: 1.4; }
  .mcs--story .mcs-card li::before { content: ""; position: absolute; left: 0; top: .55em; width: 7px; height: 7px; border-radius: 50%; background: var(--c); }
  /* the result line: a div (not a paragraph) so the site's paragraph spacing can't push it against the card edge; it sits at the same height in every card */
  .mcs.mcs--story .mcs-out { margin: 18px 20px 0; padding: 12px 0 0; border-top: 1px solid var(--rule); font-size: 14px; font-weight: 500; line-height: 1.3; color: var(--ink); }
  .mcs.mcs--story blockquote { margin-top: 44px; padding: 32px; border-radius: 20px; background: #f4f6f8; }
  .mcs--story blockquote p { font: 500 clamp(22px, 2.6cqi, 28px)/1.3 "DM Sans", sans-serif; color: var(--ink); letter-spacing: -.02em; }
  .mcs--story blockquote footer { margin-top: 12px; font-size: 14px; color: var(--muted); }
"""
CLOSE_CSS = """
  .mcs--close { display: grid; gap: 14px; justify-items: center; text-align: center; color: rgba(255, 255, 255, .78); }
  .mcs--close .mcs-next { display: grid; gap: 6px; justify-items: center; width: min(100%, 760px); padding-bottom: 36px; margin-bottom: 20px;
    border-bottom: 1px solid rgba(255, 255, 255, .14); text-decoration: none !important; color: inherit !important; }
  .mcs--close .mcs-next small { font-size: 11px; letter-spacing: .16em; text-transform: uppercase; color: rgba(255, 255, 255, .55); }
  .mcs--close .mcs-next strong { font: 600 clamp(24px, 3cqi, 32px)/1.15 "DM Sans", sans-serif; color: #fff; letter-spacing: -.02em; }
  .mcs--close .mcs-next span { font-size: 14px; border-bottom: 1px solid rgba(255, 255, 255, .35); }
  .mcs--close .mcs-next:hover span { color: #fff; border-color: #fff; }
  .mcs--close .mcs-h2 { color: #fff; }
  .mcs--close .mcs-h2 em { font-style: normal; color: var(--mint); }
  .mcs--close .mcs-btn { background: var(--mint); border-color: var(--mint); color: var(--deep) !important; }
  .mcs--close .mcs-btn:hover { background: #fff; border-color: #fff; }
  .mcs--close .mcs-pills { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 14px; }
  .mcs--close .mcs-pills p { width: 100%; font-size: 11px; letter-spacing: .16em; text-transform: uppercase; color: rgba(255, 255, 255, .55); }
  .mcs--close .mcs-pills a { border: 1px solid rgba(255, 255, 255, .3); border-radius: 999px; padding: 8px 14px; color: #fff !important; text-decoration: none !important; font-size: 14px;
    transition: background .3s, color .3s, border-color .3s; }
  .mcs--close .mcs-pills a:hover { background: var(--mint); border-color: var(--mint); color: var(--deep) !important; }
"""
FG = {MINT: NAVY, TEAL: "#ffffff", POME: "#ffffff", DEEP: "#ffffff"}

class _FG(dict):
    """Text colour for a tile: the set value, else navy on light colours and white on dark ones."""
    def __missing__(self, c):
        r, g_, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
        return NAVY if 0.2126 * r + 0.7152 * g_ + 0.0722 * b > 0.45 else "#ffffff"
FG = _FG(FG)

def render(key, preview=False):
    d = CASES[key]; g = Gaps(preview); url = f"{SITE}/our-work/{d['slug']}"
    def pill(x):
        n, u = x if isinstance(x, tuple) else (x, None)
        return (f'<li><a href="{e(u)}">{e(n)}<span aria-hidden="true"> \u2192</span></a></li>' if u else f'<li><span>{e(n)}</span></li>')
    facts = ""
    for k, v in d["facts"]:
        if isinstance(v, list):
            facts += f'<div class="mcs-wide"><dt>{e(k)}</dt><dd><ul class="mcs-pills">{"".join(pill(x) for x in v)}</ul></dd></div>'
        elif g.ok(v, "Fact: " + k) or preview:
            facts += f"<div><dt>{e(k)}</dt><dd>{e(v) if v else g.ph(k.lower())}</dd></div>"
    a = d["art"]
    layers = "".join(f'<img class="mcs-layer mcs-layer--{L[4] if len(L) > 4 else "wob"}" src="{img(L[0])}" alt="" style="left:{L[1]}%;top:{L[2]}%;width:{L[3]}%'
                     + (f';z-index:{L[5]}' if len(L) > 5 else "") + '">' for L in a["layers"])
    cc = [(DEEP, "#fff"), (POME, "#fff"), ("#fff", NAVY)]
    cos = "".join(f'<span class="mcs-co" aria-hidden="true" style="left:{x}%;top:{y}%;--cb:{cc[i][0]};--cf:{cc[i][1]};animation-delay:{i * 2.6}s">{e(t)}</span>'
                  for i, (t, x, y) in enumerate(d["callouts"]))
    hero = (f'<div class="mcs-in"><div><nav class="mcs-crumbs" aria-label="Breadcrumb"><a href="{SITE}/">Home</a><span aria-hidden="true">/</span><a href="{SITE}/our-work">Our work</a>'
            f'<span aria-hidden="true">/</span><span>{e(d["client"])}</span></nav><h1>{e(d["h1"])}</h1><p class="mcs-lede">{e(d["intro"])}</p></div><dl>{facts}</dl>'
            f'<div class="mcs-stage{" mcs-stage--bottom" if a.get("anchor") == "bottom" else ""}{" mcs-stage--cover" if a.get("cover") else ""}" style="--bg:{d["brand_colour"]}"><div class="mcs-art{" mcs-art--stage" if a.get("stage") else ""}" style="{"width:" + a["width"] if a.get("width") else ""}"><img src="{img(a["base"])}" alt="{e(a["alt"])}">{layers}{cos}</div></div></div>')
    stats = ""
    for v, l, c in d["results"]:
        if g.ok(v, "Result: " + l): stats += f'<div class="mcs-stat" style="--bg:{c};--fg:{FG[c]}"><b{count_attrs(v)}>{e(v)}</b><span>{e(l)}</span></div>'
        elif preview: stats += f'<div class="mcs-stat" style="--bg:{c};--fg:{FG[c]}"><b>{g.ph("number")}</b><span>{e(l)}</span></div>'
    results = (f'<div class="mcs-top"><div><p class="mcs-eyebrow">Results</p><h2 class="mcs-h2">What the work delivered</h2></div></div><div class="mcs-grid">{stats}</div>'
               + (f'<div class="mcs-note">{e(d["results_note"])}</div>' if d.get("results_note") else ""))
    ch = (f'<div class="mcs-challenge"><div><p class="mcs-eyebrow">The challenge</p><h2 class="mcs-h2">Where we started</h2></div><p>{e(d["challenge"])}</p></div>'
          if g.ok(d["challenge"], "The challenge") else (f'<div class="mcs-challenge"><div><p class="mcs-eyebrow">The challenge</p><h2 class="mcs-h2">Where we started</h2></div><p>{g.ph("the challenge, in two or three sentences")}</p></div>' if preview else ""))
    cards = ""
    for name, c, pts, out in d["approach"]:
        lis = "".join(f"<li>{e(p)}</li>" if g.ok(p, f"What we did on {name}") else (f"<li>{g.ph('what we did on ' + name)}</li>" if preview else "") for p in pts)
        if not lis: continue
        cards += f'<article class="mcs-card" style="--c:{c}"><h3>{e(name)}</h3><ul>{lis}</ul>' + (f'<div class="mcs-out">{e(out)}</div>' if out else "") + "</article>"
    story = (ch + f'<div class="mcs-top"><div><p class="mcs-eyebrow">What we did</p><h2 class="mcs-h2">{e(d.get("approach_title", "One plan, channel by channel"))}</h2></div>'
             f'<p class="mcs-lede">{e(d["approach_intro"])}</p></div><div class="mcs-cards">{cards}</div>')
    nx = d["next"]
    pills = "".join(f'<a href="{u}">{e(n)}</a>' for n, u in d["services"])
    close = (f'<a class="mcs-next" href="{nx[2]}"><small>Next case study</small><strong>{e(nx[1])}</strong><span>Read the {e(nx[0])} story \u2192</span></a>'
             + d.get("close_html", '<h2 class="mcs-h2">Want results like <em>these?</em></h2><p>Tell us your goal and we\u2019ll show you how we\u2019d plan it.</p>') +
             f'<a class="mcs-btn" href="{CONTACT}">Talk to our strategists <span aria-hidden="true">&rarr;</span></a>'
             f'<div class="mcs-pills"><p>Services in this case study</p>{pills}</div>')
    if d.get("videos"):
        vids = ""
        for name, room, label in d["videos"]:
            src = ("v/" if preview else "/s/") + name + ".mp4"
            vids += (f'<figure class="mcs-vid"><div class="mcs-ph"><video src="{src}" poster="{img(name + ".jpg", 360)}" controls muted loop playsinline preload="none" '
                     f'aria-label="{e(label)} video"></video><span class="mcs-chip">{e(room)}</span>'
                     f'<button type="button" class="mcs-snd" aria-label="Sound" aria-pressed="false" hidden>{SND_SVG}</button></div><figcaption>{e(label)}</figcaption></figure>')
        vt = d["videos_title"]
        mid = ("videos", wrap("videos", VID_CSS, f'<div class="mcs-top"><div><p class="mcs-eyebrow">The videos</p><h2 class="mcs-h2">{e(vt[0])}</h2></div>'
                                             f'<p class="mcs-lede">{e(vt[1])}</p></div><div class="mcs-reel">{vids}</div>', "the videos, in a row you can swipe."))
    else:
        mid = ("results", wrap("results", RES_CSS, results, "results."))
    blocks = {"hero": wrap("hero", HERO_CSS, hero, "hero with the headline, key facts and the product."),
              mid[0]: mid[1],
              "story": wrap("story", STORY_CSS, story, "the challenge and what we did, channel by channel."),
              "close": wrap("close", CLOSE_CSS, close, "next case study and call to action.", dark="#2a2829")}
    return d, url, blocks, g.missing

def build(key):
    d, url, blocks, missing = render(key)
    _, _, pblocks, _ = render(key, preview=True)
    out = os.path.join(HERE, key); os.makedirs(out, exist_ok=True)
    for i, (n, h) in enumerate(blocks.items()):
        open(os.path.join(out, f"{i + 1:02d}-{n}.html"), "w").write(h)
    results = [f"{v} {l}" for v, l, c in d["results"] if v]
    schema = [{"@context": "https://schema.org", "@type": "Article", "@id": url + "#article", "headline": d["h1"], "description": d["seo_description"],
               "url": url, "mainEntityOfPage": url, "about": {"@type": "Organization", "name": d["client"]},
               "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"}, "keywords": ", ".join(results + [s for s, _ in d["services"]])},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Our work", "item": SITE + "/our-work"},
                  {"@type": "ListItem", "position": 3, "name": d["client"], "item": url}]}]
    probe = open(os.path.join(HERE, "..", "case-cards", "homepage-header.html")).read().split("-->", 1)[1].strip()
    open(os.path.join(out, "header.html"), "w").write(
        f"<!-- MajorForm {d['client']} case study header. Paste into Page Settings > Advanced > Page Header Code Injection on this page.\n"
        "     Schema for the case study, the script that matches block headings to your site's H2 size, and "
        + ("the video player. -->\n" if d.get("videos") else "the results count-up. -->\n")
        + '<script type="application/ld+json">\n' + json.dumps(schema, indent=2, ensure_ascii=False) + "\n</script>\n" + probe + "\n" + (VIDEO_JS if d.get("videos") else COUNT_JS) + "\n")
    open(os.path.join(out, "page-settings.txt"), "w").write(f"URL slug:        /our-work/{d['slug']} (unchanged)\nSEO title:       {d['seo_title']}\nSEO description: {d['seo_description']}\n")
    bands = {"close": "#2a2829"}
    page = "".join((f"<section class='band' style='background:{bands[k]}'>{h}</section>" if k in bands else f"<div>{h}</div>") for k, h in pblocks.items())
    open(os.path.join(out, "preview.html"), "w").write(
        "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>" + e(d["client"]) + " case study</title>"
        "<body style='margin:0;background:#fff;overflow-x:hidden'><main style='max-width:1180px;margin:0 auto;padding:40px clamp(16px,4vw,40px) 0;display:grid;grid-template-columns:minmax(0,1fr);gap:80px'>"
        + page + "</main><style>.band{margin-inline:calc(50% - 50vw);padding:80px calc(50vw - 50%)}</style>" + (VIDEO_JS if d.get("videos") else COUNT_JS))
    print(d["client"], "| blocks:", list(blocks), "| KB:", [len(h) // 1024 for h in blocks.values()])
    print("  Still needed:\n    - " + "\n    - ".join(missing) if missing else "  Nothing missing.")

if __name__ == "__main__":
    for k in sys.argv[1:] or CASES: build(k)
