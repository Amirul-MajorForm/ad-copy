// The Ordinary default settings (Shopee Live). Start a line with [pin] to pin that message.
const CLIENT_NAME = 'The Ordinary';
// Which live dashboard this build works on.
const PLATFORM = { name: 'Shopee Live', liveUrl: 'https://live.shopee.sg/pc/*', livePath: '/pc/live', canPin: true };
const DEFAULT_SETTINGS = {
  running: false,
  // Google Sheet with sale dates and promo details (first tab) and product tips
  // ("Product Tips" tab). When set and read, its messages are used.
  sheetUrl: "https://docs.google.com/spreadsheets/d/1LkxVDKXy5bfTfIwPtIKdrn4k9srPUPq62d-uBrEMKOQ/edit",
  // Tab of the sheet above with product tips (Keywords | Only during sale | Pin | Tip message).
  // When it's read, it replaces the product tips below.
  tipsTabName: 'Product Tips',
  retiredSheetUrls: [],
  intervalMinutes: 10,
  jitterMinutes: 1,
  // While a product is showing, every Nth timed message is a general one (0 = never).
  generalEvery: 3,
  // Message templates used with the Google Sheet: {sale} is the sale name and
  // {voucher} {winspend} {winprize} {gift} {gifttiers} {storewide} come from that
  // sale's row. A template is skipped when a fact it uses is blank.
  generalTemplates: [
    "[pin] Welcome to The Ordinary {sale} live! Clinical formulations with integrity, made in Toronto. Tell us your skin concern 🧪",
    "[pin] LIVE VOUCHERS: {voucher}. Claim them in the bag icon 🎟️",
    "[pin] SPEND & WIN: Spend {winspend} during the live & comment your order ID to win {winprize}! 🎁",
    "FREE GIFT: {gift}! While stocks last, 1 per buyer 🎁",
    "MORE GIFTS: {gifttiers}. While stocks last, 1 per buyer 🎁",
    "STOREWIDE VOUCHERS: {storewide} 🛍️",
    "🌱 All our products are fragrance-free, vegan & cruelty-free",
    "🧪 Prep, Treat, Seal: cleanse & tone, target concerns with a serum, then moisturise & SPF. Tell us your concern & we'll build your routine",
    "New to an active? Patch test first: 1 drop on your inner forearm, left on as long as you'd wear it on your face 🔍",
    "💧 Layering serums? Go from the lightest texture to the heaviest, or start with the serum for your biggest concern",
    "☀️ Retinoids & acids go on at night. In the day, finish with our UV Filters SPF 45 Serum: no white cast, easy under makeup",
    "Quality skincare belongs to everybody: well-known ingredients at effective concentrations, at sensible prices 💬"
  ].join('\n'),
  countdownTemplates: [
    "60 | [pin] 1 hour left in our {sale} live! Our live-only deals end with the stream ✨",
    "30 | [pin] 30 minutes left! Spend {winspend} & comment your order ID to win {winprize} 🎁",
    "30 | [pin] 30 minutes left in our live! Drop your last skin questions & grab our live deals ⏰",
    "10 | [pin] Final 10 minutes of our {sale} live! Last call for our live-only deals ✨"
  ].join('\n'),
  // Countdown messages: "minutes left | message", based on the live timer and live length.
  liveDurationMinutes: 120,
  countdownMessages: [
    "60 | [pin] 1 hour left in our live! Our live-only deals end with the stream ✨",
    "30 | [pin] 30 minutes left in our live! Drop your last skin questions & grab our live deals ⏰",
    "10 | [pin] Final 10 minutes of our live! Last call for our live-only deals ✨"
  ].join('\n'),
  // Product tips: "keywords | message", sent tipDelaySeconds after a new product's
  // first message when the product name contains all the keywords.
  tipDelaySeconds: 10,
  productTips: [
    "Congested Duo, Ordinary | 🧴 Congested Duo: Niacinamide 10% + Zinc 1% & Salicylic Acid 2% Solution, to target clogged pores, whiteheads & blackheads",
    "Clarifying Duo, Ordinary | 🧴 Clarifying Duo: Balancing & Clarifying Serum + Niacinamide 10% + Zinc 1% for excess shine, the look of pores & uneven texture",
    "Spot, Soothe, Ordinary | 🎯 Spot & Soothe Duo: Sulfur 10% Powder-To-Cream for the look of breakouts + Aloe 2% + NAG 2% for post-blemish marks",
    "Sensitive Blemish, Ordinary | 🌿 Sensitive Blemish Skin Duo: Salicylic Acid 2% Anhydrous Solution + Aloe 2% + NAG 2%, for blemish-prone, sensitive skin",
    "Renewal Duo, Ordinary | ✨ Renewal Duo: GF 15% Solution for the face + NEW Lacto-PDRN 4% + B9 Eye Cream, for visible signs of aging on face & eyes",
    "Renewal Skin Set, Ordinary | ✨ Renewal Skin Set: Squalane Cleanser, GF 15% Solution, Hyaluronic Acid 2% + B5 & NMF + HA, a full age-support routine",
    "Most Loved, Ordinary | 💛 Most Loved Collection: Niacinamide 10% + Zinc 1%, Hyaluronic Acid 2% + B5 & Caffeine Solution 5% + EGCG",
    "Essentials Duo, Ordinary | 🧴 The Essentials Duo: Glycolic Acid 7% Toner + Niacinamide 10% + Zinc 1%, our top bestsellers together",
    "Lip Care Duo, Ordinary | 💋 Lip Care Duo: PHA 5% Exfoliating Lip Serum + Squalane + Amino Acids Lip Balm, to smooth & hydrate lips",
    "Soft Lip, Ordinary | 💋 The Soft Lip Set: PHA 5% Exfoliating Lip Serum + Squalane + Amino Acids Lip Balm, both full size",
    "Smooth Operator, Ordinary | ✨ Smooth Operator Set: Argireline Solution 10% + Matrixyl 10% + HA, for the look of expression lines & fine lines",
    "Double Cleansing, Ordinary | 🫧 Double Cleansing Duo: Squalane Cleanser to melt makeup, then Glucoside Foaming Cleanser for a gentle clean",
    "Age Support Set, Ordinary | ✨ The Age Support Set: Multi-Peptide Eye Serum, Multi-Peptide + HA Serum & NMF + PhytoCeramides, for early signs of aging",
    "Lip, Lash, Ordinary | 💋 The Lip & Lash Set: Squalane + Amino Acids Lip Balm + Multi-Peptide Lash & Brow Serum",
    "Bright Set, Ordinary | 🌟 The Bright Set: Glycolic Acid 7% Toner, Caffeine Solution 5% + EGCG & Alpha Arbutin 2% + HA, for brighter-looking skin",
    "Skin Support Set, Ordinary | 💧 The Skin Support Set: Niacinamide 10% + Zinc 1% + Hyaluronic Acid 2% + B5, the everyday pair",
    "Smooth Skin Set, Ordinary | ✨ Smooth Skin Set: Glucoside Foaming Cleanser, Glycolic Acid 7% Toner, Niacinamide 10% + Zinc 1% & NMF + Beta Glucan",
    "Scalp Set, Ordinary | 💇 Hair & Scalp Set: Glycolic Acid 7% Toner for the scalp + Multi-Peptide Serum for Hair Density, for fuller-looking hair",
    "Glass Skin, Ordinary | ✨ Glass Skin Set: Saccharomyces Ferment Milky Toner, Multi-Active Delivery Essence & Niacinamide 10% + Zinc 1%",
    "Barrier Support Set, Ordinary | 🛡️ Barrier Support Set: Glycolipid Cream Cleanser, NMF + PhytoCeramides & the Soothing & Barrier Support Serum",
    "Target, Treat, Ordinary | 🎯 The Target & Treat Set: Sulfur 10% Powder-To-Cream Concentrate + Niacinamide 10% + Zinc 1% 15ml",
    "Hyaluronic Set, Ordinary | 💧 The Hyaluronic Set: Hyaluronic Acid 2% + B5 in 30ml + 15ml, for home & on the go",
    "Mini Essentials, Ordinary | 💧 The Mini Essentials Set: Niacinamide 10% + Zinc 1%, Hyaluronic Acid 2% + B5 & Soothing & Barrier Support Serum, 15ml each",
    "Sensitive Skin Set, Ordinary | 🌿 The Sensitive Skin Set: Glucoside Foaming Cleanser, Soothing & Barrier Support Serum & Rice Lipids + Ectoin Microemulsion",
    "Retinol, Emulsion | 🌙 NEW Retinol 0.3% Emulsion: encapsulated retinol for retinol beginners, for smoother texture & softer-looking fine lines. PM only",
    "Asiaticoside | 💋 NEW HA + Asiaticoside Lip Treatment: visibly plumps lips instantly with no tingle, and helps the look of lip lines over time",
    "Lacto | 👁️ NEW Lacto-PDRN 4% + B9 Eye Cream: visibly tightens the eye area from the first use & helps reduce the look of under-eye bags",
    "Caffeine, Escin | ⚡ NEW Caffeine 3% + Escin 1% Serum: helps skin look well-rested & radiant instantly, firmer & more defined over time",
    "Rice Lipids | 💧 NEW Rice Lipids + Ectoin Microemulsion: feels like a serum, hydrates like a rich cream, 24-hour hydration & a dewy finish",
    "Volufiline | ✨ NEW Volufiline 92% + Pal-Isoleucine 1%: a targeted serum that visibly plumps areas prone to volume loss, e.g. temples & cheeks",
    "Lash Curl | 👁️ Lash Curl Finisher is back! A clear formula that holds lift & curl for a natural look. Curl lashes first, then root to tip",
    "Exfoliating Lip | 💋 PHA 5% Exfoliating Lip Serum: gentle exfoliation to smooth & hydrate lips. Thin layer at night, on alternate evenings",
    "Lip Balm | 💋 Squalane + Amino Acids Lip Balm: a multi-use moisturising balm for lips, elbows & cuticles",
    "Peptide, Eye | 👁️ Multi-Peptide Eye Serum targets the look of crow's feet, dark circles & eye bags with a multi-technology peptide blend",
    "Caffeine, EGCG | 👁️ Caffeine Solution 5% + EGCG: a depuffing eye serum to reduce the look of puffiness & dark circles. AM & PM",
    "Squalane, Cleanser | 🫧 Squalane Cleanser: an all-in-one balm that removes makeup & supports the moisture barrier. Soap-free & non-comedogenic",
    "Glycolipid | 🫧 Glycolipid Cream Cleanser removes makeup without stripping, to respect the skin barrier & keep skin hydrated",
    "Foaming Cleanser | 🫧 Glucoside Foaming Cleanser: a gentle foaming cleanse that maintains the moisture barrier, clinically suitable for babies",
    "Glycolic | 🍋 Glycolic Acid 7% Toner, a top 3 bestseller: smooths texture & evens tone. PM, alternate nights. Not for sensitive skin",
    "Milky Toner | 🥛 Saccharomyces Ferment Milky Toner: a gentle, non-acid exfoliating toner for smoother, brighter skin, great for sensitive skin",
    "Saccharomyces | 🥛 Saccharomyces Ferment Milky Toner: a gentle, non-acid exfoliating toner for smoother, brighter skin, great for sensitive skin",
    "Delivery Essence | 💧 Multi-Active Delivery Essence hydrates & softens skin, and preps it to help deliver the serums you apply next",
    "Peptide, Copper | 💙 Multi-Peptide + Copper Peptides 1%: our blue serum for advanced signs of aging, for firmer, more elastic-looking skin",
    "Peptide, Hair | 💇 Multi-Peptide Serum for Hair Density: a leave-in scalp serum for thicker, fuller-looking hair. A few drops at night",
    "Peptide, Lash | 👁️ Multi-Peptide Lash & Brow Serum: a light, non-greasy serum for thicker, fuller-looking lashes & brows",
    "GF 15 | ✨ GF 15% Solution: 15% growth factors to help visibly repair skin damage, boost radiance & firmness. Our most advanced age support",
    "Argireline | ✨ Argireline Solution 10% targets the look of expression lines: crow's feet, forehead lines & smile lines. Apply on those areas",
    "Matrixyl | ✨ Matrixyl 10% + HA: a firming serum for the look of fine lines, for firmer, plumper-looking skin",
    "Granactive | 🌙 Granactive Retinoid 2% Emulsion: our gentlest retinoid for fine lines, texture & tone. PM; refrigerate after opening",
    "Retinol, Squalane | 🌙 Retinol in Squalane: a water-free retinol with squalane to help with dryness, for fine lines & even tone. PM; refrigerate when opened",
    "Retinal | 🌙 Retinal 0.2% Emulsion: our strongest retinoid, for experienced retinoid users only. Start at once a week, PM",
    "Multi-Peptide, HA | ✨ Multi-Peptide + HA Serum, aka 'The Buffet': does a little of everything for early signs of aging, from crow's feet to firmness",
    "Niacinamide, Zinc | 🏆 Niacinamide 10% + Zinc 1%, a top 3 bestseller: helps the look of pores, shine & congestion while brightening. AM & PM",
    "Balancing, Clarifying | 🌿 Balancing & Clarifying Serum: a multi-active serum for visibly clearer skin, less shine & the look of pores",
    "Sulfur | 🎯 Sulfur 10% Powder-To-Cream Concentrate: a targeted treatment for the look of angry breakouts, gentle for sensitive skin",
    "Salicylic, Anhydrous | 🌿 Salicylic Acid 2% Anhydrous Solution: water-free, for a gentler BHA, ideal for new users & sensitive skin. PM",
    "Salicylic, Masque | 🖤 Salicylic Acid 2% Masque with charcoal & kaolin: 1-2x a week for max 10 minutes, for clearer, refreshed skin",
    "Salicylic, Mask | 🖤 Salicylic Acid 2% Masque with charcoal & kaolin: 1-2x a week for max 10 minutes, for clearer, refreshed skin",
    "Salicylic, Body | 🧴 Salicylic Acid 0.5% Body Serum targets body blemishes & helps smooth texture. Thin layer on clean skin",
    "Salicylic | 🌿 Salicylic Acid 2% Solution: a BHA that exfoliates inside pores to visibly reduce congestion, esp. for oily skin. PM",
    "Aloe | 🌿 Aloe 2% + NAG 2% Solution: a soothing solution for the look of post-blemish marks, redness & uneven tone",
    "Hyaluronic, B5 | 🏆 Hyaluronic Acid 2% + B5, a top 3 bestseller: 5 forms of HA for instant & all-day hydration and plumper-looking skin",
    "Marine | 🌊 Marine Hyaluronics: a very light hydrating serum, great for oily skin that wants hydration without weight",
    "Amino Acids, B5 | 💧 Amino Acids + B5: a hydrating serum that strengthens the skin barrier and boosts softness & radiance",
    "Soothing, Barrier | 🩷 Soothing & Barrier Support Serum, aka the Pink Serum: soothes & supports the skin barrier. Pink from vitamin B12, fades on skin",
    "Alpha Arbutin | 🌟 Alpha Arbutin 2% + HA: a high-strength serum for the look of dark spots & uneven tone. Can be used on the full face",
    "Multi-Antioxidant | 🌟 Multi-Antioxidant Radiance Serum: vitamin C derivative, ginseng, EGCG & a peptide for radiance & a more even tone",
    "Resveratrol | 🌟 Resveratrol 3% + Ferulic Acid 3%: a light, oil-like antioxidant serum for brighter, smoother-looking skin",
    "Pycnogenol | 🌟 Pycnogenol 5%: pine bark extract with antioxidants to brighten. Pairs well with a vitamin C routine",
    "EUK | 🌟 EUK 134 0.1%: a high-strength antioxidant serum for brighter-looking skin. A slight warming feel is normal",
    "Ascorbyl Glucoside | 🍊 Ascorbyl Glucoside Solution 12%: our gentlest vitamin C, great for sensitive skin & vitamin C beginners",
    "Tetraisopalmitate | 🍊 Ascorbyl Tetraisopalmitate 20% in Vitamin F: an oil-soluble vitamin C in a light oil, esp. for dry skin",
    "Suspension | 🍊 Vitamin C Suspension 23% + HA Spheres 2%: our strongest, most direct vitamin C, for experienced users only. PM",
    "Mandelic | 🍃 Mandelic Acid 10% + HA: our gentlest AHA for clarity, tone & texture, ideal for new acid users. PM",
    "Lactic | 🍃 Lactic Acid + HA: gentle surface exfoliation for texture & tone, with Tasmanian pepperberry. 5% for beginners, 10% for more. PM",
    "Inulin | 🧴 NMF + Inulin Body Lotion: instant & all-day hydration that strengthens the skin barrier & softens skin",
    "Niacinamide, Body | 🧴 Niacinamide 5% Face & Body Emulsion: fades the look of dark spots on face & body, tested on all skin tones",
    "Beta Glucan | 💧 NMF + Beta Glucan: a lightweight gel moisturiser for all-day hydration, great for oily, combination & sensitive skin",
    "Phyto | 🛡️ NMF + PhytoCeramides: our most nourishing moisturiser, for very dry & mature skin, to strengthen the skin barrier",
    "Moisturi, HA | 💧 Natural Moisturizing Factors + HA: the original surface hydrator, non-irritating & non-comedogenic",
    "SPF | ☀️ UV Filters SPF 45 Serum: daily broad-spectrum UVA & UVB protection, lightweight with no white cast, easy under makeup"
  ].join('\n'),
  productMessages: [
    "[pin] Now showing: {product} at {price}! Tap the bag icon to add it to cart 🛒",
    "Have questions about this product? Ask us in the comments and we'll answer live 💬",
    "Not sure if it suits your skin or routine? Tell us your skin type & concern and we'll guide you 💬"
  ].join('\n'),
  generalMessages: [
    "[pin] Welcome to The Ordinary live! Clinical formulations with integrity, made in Toronto. Tell us your skin concern 🧪",
    "🌱 All our products are fragrance-free, vegan & cruelty-free",
    "🧪 Prep, Treat, Seal: cleanse & tone, target concerns with a serum, then moisturise & SPF. Tell us your concern & we'll build your routine",
    "New to an active? Patch test first: 1 drop on your inner forearm, left on as long as you'd wear it on your face 🔍",
    "💧 Layering serums? Go from the lightest texture to the heaviest, or start with the serum for your biggest concern",
    "☀️ Retinoids & acids go on at night. In the day, finish with our UV Filters SPF 45 Serum: no white cast, easy under makeup",
    "Quality skincare belongs to everybody: well-known ingredients at effective concentrations, at sensible prices 💬"
  ].join('\n')
};

const MAX_CHARS = 150;
