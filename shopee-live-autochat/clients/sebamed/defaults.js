// Sebamed default settings (Shopee Live). Start a line with [pin] to pin that message.
const CLIENT_NAME = 'Sebamed';
// Which live dashboard this build works on.
const PLATFORM = { name: 'Shopee Live', liveUrl: 'https://live.shopee.sg/pc/*', livePath: '/pc/live', canPin: true };
const DEFAULT_SETTINGS = {
  running: false,
  // Google Sheet with sale dates and promo details (first tab) and product tips
  // ("Product Tips" tab). When set and read, its messages are used.
  sheetUrl: "https://docs.google.com/spreadsheets/d/1pYZYJNktC6Nzf1Hw39Jb6zTQJDYaxs9EtAFQ-3FlQBE/edit",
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
    "[pin] Welcome to sebamed {sale} live! pH 5.5 skincare from Germany, developed by dermatologists. Tell us your skin & hair concerns ✨",
    "[pin] LIVE VOUCHERS: {voucher}. Claim them in the bag icon 🎟️",
    "[pin] SPEND & WIN: Spend {winspend} during the live & comment your order ID to win {winprize}! 🎁",
    "FREE GIFT: {gift}! While stocks last 🎁",
    "MORE GIFTS: {gifttiers}. While stocks last 🎁",
    "STOREWIDE VOUCHERS: {storewide} 🛍️",
    "⚡ Live Flash deals: livestream-exclusive prices on our best-sellers, only while we're live!",
    "💚 Why pH 5.5? It's the natural pH of healthy skin. sebamed helps your skin barrier lock in moisture & protect against dryness",
    "🇩🇪 100% free from soap & alkali, developed by dermatologists with 400+ clinical studies. Made in Germany, for the whole family from head to toe",
    "Not sure which range? Sensitive Skin for normal to slightly dry skin, Anti-Dry for very dry skin, Clear Face for oily skin. Ask us 💬",
    "Let us know your skin or hair concerns here, and we'll recommend the right sebamed product for you 💬"
  ].join('\n'),
  countdownTemplates: [
    "60 | [pin] 1 hour left in our {sale} live! Livestream-exclusive prices & gifts end with the stream ✨",
    "30 | [pin] 30 minutes left! Spend {winspend} & comment your order ID to win {winprize} 🎁",
    "30 | [pin] 30 minutes left! Our livestream-exclusive prices & gifts end soon ⏰",
    "10 | [pin] Final 10 minutes of our {sale} live! Last call for livestream-exclusive prices & gifts ✨"
  ].join('\n'),
  // Countdown messages: "minutes left | message", based on the live timer and live length.
  liveDurationMinutes: 120,
  countdownMessages: [
    "60 | [pin] 1 hour left in our live! Livestream-exclusive prices & gifts end with the stream ✨",
    "30 | [pin] 30 minutes left! Our livestream-exclusive prices & gifts end soon ⏰",
    "10 | [pin] Final 10 minutes of our live! Last call for livestream-exclusive prices & gifts ✨"
  ].join('\n'),
  // Product tips: "keywords | message", sent tipDelaySeconds after a new product's
  // first message when the product name contains all the keywords.
  tipDelaySeconds: 10,
  productTips: [
    "Baby, Lip | 👶 Baby sebamed Lip Balm: extra-mild with shea butter, jojoba oil & vitamin E to protect delicate little lips from dryness 💋",
    "Baby, Diaper | 👶 Baby sebamed Diaper Rash Cream forms a protective barrier against wetness & soothes irritation, while staying at pH 5.5 🧷",
    "Baby, Facial | 👶 Baby sebamed Protective Facial Cream: daily moisture for delicate baby cheeks, with hyaluronic acid to help prevent dryness & irritation 🍼",
    "Baby, Extra Soft | 👶 Baby sebamed Cream Extra Soft: a rich cream with jojoba oil & shea butter for dry patches needing more nourishment 🧸",
    "Baby, Lotion | 🍼 Baby sebamed Body Lotion: lightweight daily moisturiser that hydrates & soothes sensitive baby skin, with chamomile 🌼",
    "Baby, Bubble | 🛁 Baby sebamed Bubble Bath: extra-mild, no-tears pH 5.5 bath for toddlers 2 years & up, keeps delicate skin smooth & comfortable 🫧",
    "Baby, Shampoo | 👶 Baby sebamed Children's Shampoo: extra-mild & no-tears, gently cleanses delicate hair & scalp with soothing chamomile 🌼",
    "Baby, Bar | 👶 Baby sebamed Cleansing Bar: extra-mild pH 5.5 bar made for delicate baby skin. Lather in your hands, then spread the foam 🧼",
    "Baby, Wash | 👶 Baby sebamed Gentle Wash: extra-soft, no-tears pH 5.5 cleanser for face & body, suitable from newborn 🍼",
    "Baby | 👶 Baby sebamed is pH 5.5 care for newborns up to 12 years, made for sensitive baby skin whose protective layer is still developing 🍼",
    "Intimate, Menopause | 🌷 Feminine Intimate Wash pH 6.8 for women 50+: made for the change in intimate pH during & after menopause, to help soothe & moisturise",
    "Intimate, 6.8 | 🌷 Feminine Intimate Wash pH 6.8 for women 50+: made for the change in intimate pH during & after menopause, to help soothe & moisturise",
    "Intimate | 🌸 Feminine Intimate Wash pH3.8! Specially formulated for women 15–50 to maintain natural acidic pH balance, helping prevent dryness & irritation!",
    "Urea, Shampoo | 💧 sebamed Relief Shampoo 5% Urea! For extremely dry, itchy scalp (not dandruff)! Moisturises, relieves redness & itching, removes dry, flaky skin!",
    "Urea, Foot | 🦶 Repair Foot Cream 10% Urea softens rough, cracked & flaky feet and relieves tightness & itching, especially for very dry heels",
    "Urea, Hand | 🤲 Relief Hand Cream 5% Urea relieves tightness, roughness & itching of very dry hands, including between the fingers",
    "Urea, Face | 💧 Relief Face Cream 5% Urea: intensive facial moisture that soothes itching & tightness of very dry facial skin",
    "Urea, Lotion | 💧 Repair Lotion 10% Urea for rapid relief of very dry, rough & flaky body skin. Relieves itching & helps prevent moisture loss",
    "Urea | 💧 Our Extreme Dry Skin range with Urea gives intense moisture for very dry skin. A slight tingle is normal; prefer none? Try Anti-Dry",
    "Dandruff | 🏆 sebamed Anti-Dandruff Shampoo! Clinically tested to reduce dandruff by 50% in just 14 days! Helps relieve itchy scalp, redness & excess oil!",
    "Hair Loss | 💪 sebamed Anti-Hairloss Shampoo! Supports scalp circulation to nourish hair roots & reduce hair fall, even hereditary thinning, with regular use!",
    "Everyday, Shampoo | 🫧 sebamed Everyday Shampoo! Extra-mild pH5.5 for daily washing! Protects the scalp barrier, prevents dryness & irritation, adds shine & volume!",
    "Repair, Shampoo | ✨ Repair Shampoo helps smooth damaged hair & restore moisture balance and shine. Great for coloured or chemically treated hair",
    "Conditioner | ✨ Repair Conditioner with argan oil & silk protein improves shine, volume & manageability, and pairs with any sebamed shampoo",
    "Energi | 💪 sebamed For Men Energizing Shampoo & Body Wash: a 2-in-1 for hair, scalp & body. Great after the gym or sports 🏃",
    "Starter Kit | ✨ Clear Face Starter Kit 3-step care for oily, acne-prone skin: antibacterial cleansing foam 50ml, deep cleansing toner 50ml, mattifying cream 10ml!",
    "Pimple | 🎯 Clear Face Anti-Pimple Gel targets individual pimples to dry them out quickly while soothing the skin around them",
    "Toner | 🌿 Clear Face Facial Toner removes remaining excess oil & impurities after cleansing, to prep blemish-prone skin",
    "Care Gel | 💦 Clear Face Care Gel: lightweight, non-greasy moisture for oily skin. Hydrated skin produces less excess oil 💧",
    "Mattifying | 🌟 Clear Face Mattifying Cream hydrates while helping control shine & sebum, for a matte finish on oily skin",
    "Foam | 🫧 Clear Face Antibacterial Cleansing Foam removes excess oil & helps fight blemish-causing bacteria, with a gentle foam",
    "Scrub | ✨ Clear Face Gentle Scrub removes flaky dead skin & excess oil to help with blackheads. Not for use on active acne",
    "Clear Face, Bar | 🧼 Clear Face Cleansing Bar for pore-deep cleansing of oily, blemish-prone skin, face & body. Lather in hands first",
    "Clear Face | ✨ Clear Face is our pH 5.5 range for oily, blemish-prone skin. Tell us your skin concern & we'll suggest a routine 💬",
    "Day, Defen | ☀️ Anti-Dry Day Defence Cream: lightweight daytime moisture with phytosterols to relieve tightness & irritation of very dry skin",
    "Night | 🌙 Anti-Dry Night Intensive Cream: richer overnight care to replenish moisture & support recovery of very dry skin",
    "Emulsion | 🚿 Anti-Dry Derma-Soft Wash Emulsion: an extra-mild wash that cleanses very dry skin while helping protect against dehydration",
    "Anti-Dry | 💧 Anti-Dry Hydrating Body Lotion relieves tightness, burning & itching of very dry, eczema-prone skin, with phytosterols",
    "Hydrating, Lotion | 💧 Anti-Dry Hydrating Body Lotion relieves tightness, burning & itching of very dry, eczema-prone skin, with phytosterols",
    "Olive, Bar | 🫒 Olive Cleansing Bar: soap-free pH 5.5 with olive oil & aloe vera for sensitive to very dry skin. Lather in your hands first",
    "Olive | 🫒 Olive Face & Body Wash: extra-mild & soap-free, with a milky texture & pleasant olive scent for sensitive, dry skin",
    "Shower Oil | 🥑 Shower Oil with avocado oil: cleanses & replenishes lipids for skin that feels tight after showering, non-clogging",
    "Fresh Shower | 🏃 Fresh Shower: a mild, refreshing body wash for daily showers & after sports, with niacinamide for the skin barrier",
    "Cleansing Bar | 💚 Our iconic green Cleansing Bar: soap-free pH 5.5 for gentle, pore-deep cleansing. Lather in your hands, then spread the foam",
    "Facial Cleanser, Oily | 🫧 Gentle Facial Cleanser for oily & combination skin removes excess oil & impurities while keeping the skin's natural balance",
    "Facial Cleanser | 🫧 Gentle Facial Cleanser for normal to dry skin: pH 5.5 cleansing with silk protein, for skin that feels tight after washing",
    "Face & Body Wash | 💚 Our #1 best-seller! Soap-free pH 5.5 Liquid Face & Body Wash cleanses gently & helps protect sensitive skin from dehydration",
    "Moisturi, Lotion | 🌼 Our top-selling Moisturizing Body Lotion: fast-absorbing & non-greasy for humid days, supports barrier recovery in 2 days",
    "Moisturi, Cream | ✨ Moisturizing Face Cream with 2% vitamin E: everyday pH 5.5 moisture that hydrates & protects sensitive skin",
    "Hand, Nail | 💅 Hydrating Hand + Nail Balm softens & soothes stressed hands and cares for nails & cuticles. Great for frequent hand washers",
    "Deo, Lime | 🍋 Fresh Deodorant Lime spray: refreshing citrus scent with everyday odour protection, gentle on sensitive skin",
    "Deo, Roll | 🌿 Fresh Deo Active roll-on: pH 5.5 odour protection up to 48 hours, no white cast & gentle on sensitive underarms",
    "Deo | 🌿 Fresh Deodorant Active spray: everyday odour protection that respects sensitive skin, with soothing bisabolol",
    "Lip Defen | 💋 Top-selling Lip Defense SPF30: moisturising lip care with SPF30 sun protection & a slight tint, with jojoba oil & vitamin E",
    "Lip Repair | 💋 Lip Repair: intensive care with shea butter & jojoba oil for very dry, cracked lips when a basic lip balm isn't enough",
    "Stretch | 🤰 Anti-Stretch Mark Cream supports skin elasticity as skin stretches, e.g. in pregnancy, with avocado oil & shea butter"
  ].join('\n'),
  productMessages: [
    "[pin] Now showing: {product} at {price}! Grab it at our livestream-exclusive price 🛒",
    "Have questions about this product? Ask us in the comments and we'll answer live 💬",
    "Not sure if it suits you? Share your skin or hair concern and we'll recommend a match 💬"
  ].join('\n'),
  generalMessages: [
    "[pin] Welcome to sebamed live! pH 5.5 skincare from Germany, developed by dermatologists. Tell us your skin & hair concerns ✨",
    "FREE GIFT: Liquid Face & Body Wash 20ml (worth $2.40) with min spend $20! While stocks last 🎁",
    "MORE GIFTS: Spend $45: + Anti-Dandruff Shampoo 200ml. Spend $65: + Moisturizing Body Lotion 400ml (worth $51.90 in total). While stocks last 🎁",
    "⚡ Live Flash deals: livestream-exclusive prices on our best-sellers, only while we're live!",
    "💚 Why pH 5.5? It's the natural pH of healthy skin. sebamed helps your skin barrier lock in moisture & protect against dryness",
    "🇩🇪 100% free from soap & alkali, developed by dermatologists with 400+ clinical studies. Made in Germany, for the whole family from head to toe",
    "Not sure which range? Sensitive Skin for normal to slightly dry skin, Anti-Dry for very dry skin, Clear Face for oily skin. Ask us 💬",
    "Let us know your skin or hair concerns here, and we'll recommend the right sebamed product for you 💬"
  ].join('\n')
};

const MAX_CHARS = 150;
