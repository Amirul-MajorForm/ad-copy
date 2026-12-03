// Blackmores default settings (Shopee Live). Start a line with [pin] to pin that message.
const CLIENT_NAME = 'Blackmores';
// Which live dashboard this build works on.
const PLATFORM = { name: 'Shopee Live', liveUrl: 'https://live.shopee.sg/pc/*', livePath: '/pc/live', canPin: true };
const DEFAULT_SETTINGS = {
  running: false,
  // Google Sheet with sale dates and promo details (first tab) and product tips
  // ("Product Tips" tab). When set and read, its messages are used.
  sheetUrl: "https://docs.google.com/spreadsheets/d/1yrjHVDWsel_lJk_AJhcoa1WaGy6ee7aAYEQ-PAMsFD0/edit",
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
    "[pin] Welcome to Blackmores {sale} live! Trusted in natural health for over 90 years. Tell us your wellness goals & we'll help ✨",
    "[pin] LIVE VOUCHERS: {voucher}. Claim them in the bag icon 🎟️",
    "[pin] SPEND & WIN: Spend {winspend} during the live & comment your order ID to win {winprize}! 🎁",
    "FREE GIFT: {gift}! While stocks last 🎁",
    "MORE GIFTS: {gifttiers}. While stocks last 🎁",
    "STOREWIDE VOUCHERS: {storewide}. Vouchers are stackable 🎟️",
    "Not sure which supplement suits you? Tell us your goal (energy, sleep, immunity, skin or joints) & we'll suggest one 💬",
    "🔬 Our active ingredients are tested to meet the label right up to expiry, not just at manufacturing",
    "🌙 Halal-certified range (except Valerian Forte), with vegetarian-friendly options too. Ask us which ones!",
    "🚚 Shipping takes 2-3 working days. Seeing a different price from a friend? It depends on the vouchers you each have 🎟️",
    "💚 Thank you to everyone who has ordered! Supplements support a balanced diet; results may vary. Consult your doctor if unsure 🩺"
  ].join('\n'),
  countdownTemplates: [
    "60 | [pin] 1 hour left in our {sale} live! Our livestream deals end with the stream ✨",
    "30 | [pin] 30 minutes left! Spend {winspend} & comment your order ID to win {winprize} 🎁",
    "30 | [pin] 30 minutes left in our live! Ask us your last questions & grab our livestream deals ⏰",
    "10 | [pin] Final 10 minutes of our {sale} live! Last call for our livestream deals ✨"
  ].join('\n'),
  // Countdown messages: "minutes left | message", based on the live timer and live length.
  liveDurationMinutes: 120,
  countdownMessages: [
    "60 | [pin] 1 hour left in our live! Our livestream deals end with the stream ✨",
    "30 | [pin] 30 minutes left in our live! Ask us your last questions & grab our livestream deals ⏰",
    "10 | [pin] Final 10 minutes of our live! Last call for our livestream deals ✨"
  ].join('\n'),
  // Product tips: "keywords | message", sent tipDelaySeconds after a new product's
  // first message when the product name contains all the keywords.
  tipDelaySeconds: 10,
  productTips: [
    "Immune Shield | 🛡️ Immune Shield Bundle: our immunity picks in one set, to support your immune system every day. Ask us what's inside!",
    "Eye, Immune | 👀 Eye & Immune Bundle: supports healthy eyes & immunity in one set, great for long screen days 💻",
    "Runner | 🏃 Runner's Recharge Bundle: supports energy, muscles & joints for active days. Ask us what's inside!",
    "Heart, Vitality | ❤️ Heart & Vitality Bundle: supports heart health & everyday energy in one set. Ask us what's inside!",
    "Fizzers, Energy | 🫐 Fizzers bEnergy & Focus (blueberry): Siberian ginseng, iron & zinc to support energy & mental performance. Mix, sip or let it fizz!",
    "Fizzers, Immune | 🍊 Fizzers Triple Immune Support (orange): vitamin C, D3 & zinc to support immune system health. 99% sugar free!",
    "Fizzers, Glow | 🍓 Fizzers Skin & Hair Glow (mixed berry): vitamin C, B3 & zinc to support collagen formation & skin integrity ✨",
    "Fizzers, Skin | 🍓 Fizzers Skin & Hair Glow (mixed berry): vitamin C, B3 & zinc to support collagen formation & skin integrity ✨",
    "Fizzers, Muscle | 🍏 Fizzers Muscle & Endurance (strawberry & apple): 250mg magnesium to support muscle function & relaxation 💪",
    "Fizzers | 🫧 Blackmores Fizzers: fast-dissolving fizzy granules, no big tablets to swallow! 99% sugar free & Halal-certified",
    "Gummies, Immune | 🍬 SuperKids Immune Support Gummies (3-12 yrs): vitamin C & zinc to support healthy immune function. Natural fruit flavours!",
    "Gummies, Calcium | 🦴 SuperKids Calcium + D3 Growth Gummies (3-12 yrs): support healthy bone growth & strong teeth. Chew 2 a day with food",
    "Gummies, Prebiotic | 🌱 SuperKids Fibre Prebiotics Gummies (3-12 yrs): inulin fibre to support healthy digestion & regular bowel movements",
    "Gummies, Fibre | 🌱 SuperKids Fibre Prebiotics Gummies (3-12 yrs): inulin fibre to support healthy digestion & regular bowel movements",
    "Superkids, Gummies | 🍬 NEW SuperKids Gummies for ages 3-12: great-tasting natural fruit flavours, no artificial sweeteners, colours or flavours!",
    "Bright Eye | 👀 SuperKids Bright Eye Protect: lutein & zeaxanthin to support kids' healthy eyesight, great with screen time. Blueberry chewable",
    "Strong Bone | 🦴 SuperKids Strong Bone Builder: calcium, D3 & colostrum to support healthy bones & teeth. 1 tablet = half a cup of milk!",
    "Study Buddy | 📚 SuperKids Study Buddy: DHA, iron & zinc to support brain development & learning. Orange raspberry chewable",
    "Superkids, Multi | 🍓 SuperKids Multi Chewables: 18+ essential nutrients for picky eaters, supports immunity & energy. 99.5% sugar free!",
    "Multivitamin, Women | 🌸 Multivitamins for Women: 24 nutrients incl. Siberian ginseng to support energy & immunity, with 8-hour sustained release",
    "Multivitamin, Men | 💪 Multivitamins for Men: 23 nutrients incl. zinc & selenium to support energy & immunity, with 8-hour sustained release",
    "Multivitamin, for 50 | 🌿 Multivitamins for 50+: 23+ nutrients to support heart, bone, eye & immune health, with 8-hour sustained release",
    "Multivitamin, Vitality | ⚡ Multivitamins + Vitality: 20 vitamins & minerals plus black seed oil, to support energy, immunity & skin. Just 1 a day",
    "Multivitamin, Mineral | 🛡️ Multivitamin + Minerals: your daily nutritional insurance, supports energy & immunity with 1 tablet a day. For ages 12+",
    "Family, Bio C | 🍊 Family Bio C 500 Chewables: vitamin C with bioflavonoids for immune support, gentle on the stomach. From 4 years old",
    "Bio C, 1000 | 🍊 Bio C 1000: our highest-strength vitamin C with bioflavonoids, to support immune function. Take after food",
    "Buffered | 🍊 Buffered C 500: low-acid, gentle on the stomach, with 8-hour sustained release for consistent immune support",
    "Vitamin C 500 | 🍊 Vitamin C 500mg: daily vitamin C to support immune function, collagen production & antioxidant protection",
    "Sunny D | ☀️ Sunny D 1000: high-dose vitamin D3 to support immunity, calcium absorption & muscle strength",
    "Cal-D | 🦴 Cal-D: 600mg calcium with vitamin D3 to support calcium absorption & stronger bones",
    "Bio E | 🌻 Bio E 500IU: naturally sourced vitamin E, an antioxidant to support heart & skin health",
    "Plant, Omega | 🌱 Plant-Based Omega-3 Mini: omega-3 from microalgae & flaxseed, the very source of omega-3, in an easy mini capsule",
    "Omega, Ultra | 🐟 Omega Ultra: 4x the EPA & DHA (1200mg) in just 1 capsule a day, to support heart, brain & eye health",
    "Triple | 🐟 Omega Triple Concentrated: 3x EPA & DHA (900mg) in 1 capsule a day. Vanilla flavoured, no fishy burps!",
    "High DHA | 🧠 Omega High DHA: 4x higher DHA (500mg) to support brain & eye health. Pregnant? Check with your doctor first 🩺",
    "Omega, Mini | 🐟 Omega Mini: regular omega-3 strength in a smaller capsule that's easier to swallow",
    "Odourless | 🐟 Odourless Fish Oil: supports heart, skin, eye & brain health. Every batch tested for mercury & other contaminants",
    "Evening Primrose, Fish Oil | 🌼 Evening Primrose Oil + Fish Oil: omega-6 & omega-3 together to support skin moisture & women's wellbeing",
    "Evening Primrose | 🌼 NEW Evening Primrose Oil 1000mg: cold-pressed, with 100mg GLA to support skin hydration & women's health",
    "Fish Oil | 🐟 Blackmores fish oil: from small fish, processed within 24h & 30+ quality checks before bottling. No fishy burps!",
    "CoQ10, 150 | ❤️ CoQ10 150mg: higher-strength CoQ10 to support energy & heart health. On medication? Check with your doctor 🩺",
    "CoQ10 | ❤️ CoQ10 50mg: natural CoQ10 drops as we age; this supports energy, stamina & heart health, made by natural fermentation",
    "Cholesterol | ❤️ Cholesterol Health: plant sterols to support healthy cholesterol levels as part of a balanced diet",
    "Ultra Move | 🏃 NEW Ultra Move: 5 actives incl. glucosamine, chondroitin & calcium for 3-in-1 joint, bone & muscle support. No sugar added",
    "Joint Mobility | 🦵 Joint Mobility Plus: patented UC-II collagen with vitamins C & D to support joint mobility & flexibility. 1 chewable a day",
    "Joint Formula | 🦵 Joint Formula Advanced with MSM: glucosamine, chondroitin & MSM, key building blocks to support joint & cartilage health",
    "Glucosamine | 🦵 Glucosamine Sulfate 1500: vegetarian, non-GMO glucosamine to support cartilage, joint flexibility & mobility",
    "Celery | 🌿 Celery 7000: celery seed extract to support healthy uric acid levels & joint comfort as part of a balanced diet",
    "Magnesium, Glycinate | 💤 NEW Magnesium Glycinate: well-absorbed & gentle on the stomach, supports muscle relaxation, sleep & healthy stress response",
    "Magnesium | 💪 Bio Magnesium: with D3, C & B6, supports muscle function & relaxation, plus energy & nervous system health",
    "Valerian | 😴 Valerian Forte: naturally derived valerian herb to support falling asleep, especially during busy, stressful weeks",
    "Deep Sleep | 🌙 Deep Sleep: melatonin & L-theanine to support deeper, better-quality sleep. Orange chewable, for short-term use (up to 10 days)",
    "Beauty Sleep | 😴 Beauty Sleep supports a good night's sleep while nourishing your skin ✨",
    "Performance | ⚡ B Performance Complex: B vitamins, magnesium & zinc to support energy & focus for busy days. Vegetarian & vegan friendly",
    "Marine Collagen | ✨ NEW Marine Collagen Powder 5000mg: hydrolysed fish collagen types I & III with vitamin C & biotin. No sugar added",
    "Collagen, Powder | ✨ NEW Marine Collagen Powder 5000mg: hydrolysed fish collagen types I & III with vitamin C & biotin. No sugar added",
    "Collagen | ✨ Collagen 10,000mg drink: hydrolysed fish collagen to support skin elasticity & hydration. Apple taste, no fishy smell!",
    "Hair, Scalp | 💇 Hair + Scalp Ultra: zinc, biotin, collagen & patented Keranat to support healthy hair & scalp from within",
    "Nails, Hair | 💅 Nails Hair Skin Advanced: supports stronger nails & hair, with benefits for your skin too",
    "Skin Rejuvenation | 💧 Skin Rejuvenation: hyaluronic acid & collagen to support skin hydration, firmness & elasticity from within",
    "Complexion | ✨ Complexion Renewal: 250mg glutathione with vitamin C & green tea, antioxidants to support skin brightness & immunity",
    "Radiant | 🌟 Ultimate Radiant Skin: collagen & antioxidants for 30+, to support skin firmness, smoothness & radiance",
    "Menolife, Post | 🌸 NEW Post Menolife Wellness for women 50+: calcium, D3, magnesium & L-theanine to support bones, a calm mind & energy",
    "Menolife | 🌸 NEW Menolife Balance for women 40+: plant-based saffron, fenugreek & ashwagandha to support emotional wellbeing & sleep quality",
    "Conceive | 🤍 Conceive Well Gold: preconception nutrition with folic acid, iodine, iron & omega-3. Best started 3-6 months ahead; ask your doctor 🩺",
    "Pregnancy | 🤰 Pregnancy & Breastfeeding Advanced: 20 nutrients incl. folic acid, iron & fish oil for mums & baby. Consult your doctor 🩺",
    "Folate | 🤍 Folate: 500mcg folic acid to support maternal folate before, during & after pregnancy. 1 a day; consult your doctor 🩺",
    "Power Up | 💪 Power Up for men: natural fenugreek, ashwagandha & maca to support energy, vitality & stamina",
    "Probiotic, 30 Billion | 🦠 Ultra Max Probiotics+ 30 Billion: 5 strains with prebiotic to support gut health & digestion. No fridge needed!",
    "Probiotic, 10 Billion | 🦠 Probiotics+ 10 Billion: 4 strains with prebiotic to support digestive balance & gut health. No fridge needed!",
    "Stomach Settler | 🫚 Stomach Settler: ginger root to support digestive comfort, e.g. when travelling. For ages 12+",
    "Vision Care | 👀 Vision Care + Energy: patented Lutemax & astaxanthin to support eye health, mental focus & energy",
    "Blue Light | 💻 Blue Light Defence: lutein & zeaxanthin to support eye macula health & visual function, great for screen days"
  ].join('\n'),
  productMessages: [
    "[pin] Now showing: {product} at {price}! Tap the bag icon to grab it 🛒",
    "Have questions about this product? Ask us in the comments and we'll answer live 💬",
    "Not sure if it's right for you? Share your wellness goal and we'll recommend a match 💬"
  ].join('\n'),
  generalMessages: [
    "[pin] Welcome to Blackmores live! Trusted in natural health for over 90 years. Tell us your wellness goals & we'll help ✨",
    "STOREWIDE VOUCHERS: $3 off min spend $50 & $5 off min spend $80. Vouchers are stackable 🎟️",
    "Not sure which supplement suits you? Tell us your goal (energy, sleep, immunity, skin or joints) & we'll suggest one 💬",
    "🔬 Our active ingredients are tested to meet the label right up to expiry, not just at manufacturing",
    "🌙 Halal-certified range (except Valerian Forte), with vegetarian-friendly options too. Ask us which ones!",
    "🚚 Shipping takes 2-3 working days. Seeing a different price from a friend? It depends on the vouchers you each have 🎟️",
    "💚 Thank you to everyone who has ordered! Supplements support a balanced diet; results may vary. Consult your doctor if unsure 🩺"
  ].join('\n')
};

const MAX_CHARS = 150;
