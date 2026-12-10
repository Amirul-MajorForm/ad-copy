// LYCOCELLE default settings (Shopee Live). Start a line with [pin] to pin that message.
const CLIENT_NAME = 'LYCOCELLE';
// Which live dashboard this build works on.
const PLATFORM = { name: 'Shopee Live', liveUrl: 'https://live.shopee.sg/pc/*', livePath: '/pc/live', canPin: true };
const DEFAULT_SETTINGS = {
  running: false,
  // Google Sheet with sale dates and promo details (first tab) and product tips
  // ("Product Tips" tab). When set and read, its messages are used.
  sheetUrl: "https://docs.google.com/spreadsheets/d/1bQCTXGHOCM9e1tZ3TtxicCInplMMMzOU9PRqCIQkRuo/edit",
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
    "[pin] Welcome to LYCOCELLE {sale} live! Perfume-grade home care, born in New Zealand. Which scent are you? Tell us 🌸",
    "[pin] LIVE VOUCHERS: {voucher}. Claim them in the bag icon 🎟️",
    "[pin] SPEND & WIN: Spend {winspend} during the live & comment your order ID to win {winprize}! 🎁",
    "FREE GIFT: {gift}! While stocks last 🎁",
    "MORE GIFTS: {gifttiers}. While stocks last 🎁",
    "STOREWIDE VOUCHERS: {storewide} 🛍️",
    "🌸 Our scents are developed with Givaudan & dsm-firmenich, the fragrance houses behind many luxury perfumes",
    "🇳🇿 Born in New Zealand in 2009. Plant-based formulas; our laundry range is free from phosphates, chlorine bleach & fluorescent brighteners",
    "Fig & Sandalwood, Magnolia & Gardenia, Osmanthus & Sake or Sandalwood & Jasmine? Comment your scent pick 💬",
    "Tell us your laundry problem (sour indoor drying, stains, static or food smells) and we'll match the right product 💬",
    "🧺 Pair the detergent with the softener in the same scent for matching fragrance. Ask us which pair suits you!"
  ].join('\n'),
  countdownTemplates: [
    "60 | [pin] 1 hour left in our {sale} live! Our live-only deals & gifts end with the stream ✨",
    "30 | [pin] 30 minutes left! Spend {winspend} & comment your order ID to win {winprize} 🎁",
    "30 | [pin] 30 minutes left in our live! Ask your last scent questions & grab our live deals ⏰",
    "10 | [pin] Final 10 minutes of our {sale} live! Last call for our live-only deals & gifts ✨"
  ].join('\n'),
  // Countdown messages: "minutes left | message", based on the live timer and live length.
  liveDurationMinutes: 120,
  countdownMessages: [
    "60 | [pin] 1 hour left in our live! Our live-only deals & gifts end with the stream ✨",
    "30 | [pin] 30 minutes left in our live! Ask your last scent questions & grab our live deals ⏰",
    "10 | [pin] Final 10 minutes of our live! Last call for our live-only deals & gifts ✨"
  ].join('\n'),
  // Product tips: "keywords | message", sent tipDelaySeconds after a new product's
  // first message when the product name contains all the keywords.
  tipDelaySeconds: 10,
  productTips: [
    "Perfume Oil | ✨ Perfume Oil Laundry Pods: perfume-oil scent lasting up to 60 days (brand-tested), with 6 essential oils, in a collectible pearl-chain bucket",
    "6-in-1 | 💜 6-in-1 Capsules: detergent, scent beads, softener, colour care, antibacterial & odour removal in 1 capsule. Scent up to 30 days!",
    "Capsule | 💜 6-in-1 Capsules: detergent, scent beads, softener, colour care, antibacterial & odour removal in 1 capsule. Scent up to 30 days!",
    "Detergent, 90ml | 🧴 Try our Fragrant Enzyme Detergent in 90ml: find your favourite of the 4 scents, then go big with the 1.7L!",
    "Detergent | 🌸 Fragrant Enzyme Detergent: AROMASCOPE® real-flower scent up to 72 hrs, and 7 enzymes for curry, chilli oil & makeup stains",
    "Laundry Liquid, Four Seasons | 🌸 Fragrant Enzyme Detergent: AROMASCOPE® real-flower scent up to 72 hrs, and 7 enzymes for curry, chilli oil & makeup stains",
    "Softener, 120ml | ☁️ Can't pick a scent? The Softener trial set has 4 x 120ml, one of each scent. Then go for the 1000ml!",
    "Softener | ☁️ Fragrance Fabric Softener: softer, anti-static clothes with scent up to 30 days. Same 4 scents as our detergent, so they match!",
    "Lingerie, 40ml | 🧳 Lingerie Laundry Liquid 40ml travel size: test it on your toughest stain, and it fits right in your toiletry pouch",
    "Lingerie | 🩲 Lingerie Laundry Liquid: patented formula lifts blood stains up to 72 hrs old with a 10-sec rub. Lab-tested >99.9% antibacterial",
    "Innerwear | 🩲 Lingerie Laundry Liquid: patented formula lifts blood stains up to 72 hrs old with a 10-sec rub. Lab-tested >99.9% antibacterial",
    "Spray, 30ml | 🌹 Delicate Spray 30ml in Morning Dew: a bag-sized refresh after hotpot or your commute. Zero alcohol, fabric only",
    "Spray | 🌿 Fragrance Delicate Spray: refresh blazers & bags between washes. Removes food & smoke odours, zero alcohol. Fabric only",
    "Floor | 🧽 Eucalyptus Oil Floor Cleaner: plant-based, cuts grease & leaves a beeswax shine. Safe for babies & pets when diluted correctly",
    "Hand Wash | 🫧 Fragrance Hand Washing Mousse in White Sandalwood & Longjing Green Tea: a light mousse that cleans without stripping moisture",
    "Mousse | 🫧 Fragrance Hand Washing Mousse in White Sandalwood & Longjing Green Tea: a light mousse that cleans without stripping moisture"
  ].join('\n'),
  productMessages: [
    "[pin] Now showing: {product} at {price}! Tap the basket and choose your scent 🛒",
    "Have questions about this product? Ask us in the comments and we'll answer live 💬",
    "Can't decide on a scent? Tell us what you like (floral, woody or sweet) and we'll recommend one 💬"
  ].join('\n'),
  generalMessages: [
    "[pin] Welcome to LYCOCELLE live! Perfume-grade home care, born in New Zealand. Which scent are you? Tell us 🌸",
    "🌸 Our scents are developed with Givaudan & dsm-firmenich, the fragrance houses behind many luxury perfumes",
    "🇳🇿 Born in New Zealand in 2009. Plant-based formulas; our laundry range is free from phosphates, chlorine bleach & fluorescent brighteners",
    "Fig & Sandalwood, Magnolia & Gardenia, Osmanthus & Sake or Sandalwood & Jasmine? Comment your scent pick 💬",
    "Tell us your laundry problem (sour indoor drying, stains, static or food smells) and we'll match the right product 💬",
    "🧺 Pair the detergent with the softener in the same scent for matching fragrance. Ask us which pair suits you!"
  ].join('\n')
};

const MAX_CHARS = 150;
