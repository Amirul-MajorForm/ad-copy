/**
 * Shiseido Professional | Shopee Live Sales: auto-update from the "Mechanic" tab of the
 * [SG] Henkel Group Shopee Live x MajorForm x ClickAsia sheet.
 *
 * Every hour this reads the Shiseido Professional part of the Mechanic tab, where each
 * column next to "Shopee" is one campaign headed by its name and dates, e.g.
 * "1.1 (31 Dec 8pm - 3 Jan)", "Jan Payday (24 Jan 8pm - 27 Jan)", or "BAU", and writes:
 *  - the BAU column into the Everyday row,
 *  - each dated column into a sale row for those dates (campaigns already over are
 *    left alone).
 * A sale row is the same sale when it has the same dates, or the same name and
 * overlapping dates. Upcoming sale rows that the Mechanic tab doesn't list are removed
 * (rows that have started, the Everyday row and EXAMPLE rows stay). The plugin then
 * reads the sales sheet as usual.
 *
 * Only the Shiseido Professional offer cells of the Mechanic tab are read: no other tab,
 * and no hidden rows (the team hides rows that aren't in use).
 *
 * Extra messages: lines this script writes are remembered in a note on that cell and
 * replaced on each run; lines the team adds themselves are kept.
 *
 * Setup (once): in the sales sheet, Extensions > Apps Script, paste this file over the
 * old code, save, pick "setup" in the function list, click Run and allow access.
 * After that it runs by itself every hour. To update straight away, use the sheet's
 * "Live Sales" menu > Update from promo sheet now.
 *
 * What the team keeps the same in the Mechanic tab:
 *  - a "Shiseido Professional" cell, with "Shopee" below it and one column per campaign
 *    to its right, each headed "Name (dates)" or "BAU";
 *  - the labels in that column (Live Flash, Store Vouchers, Live Vouchers, Store GwP,
 *    Live GwP, Live Spend and Wins, Heroes to push (Bundles), Other promo, ...);
 *  - the next brand's name cell ends the Shiseido part.
 * Anything it can't read is listed in the sales sheet's "Auto source" column.
 */

const PROMO_SHEET_ID = '1ITlmxMSIbLvDR0s-Kh3tfHwlqESKGi5-e9pv6Dga9ec';
const PROMO_TAB = 'Mechanic';
const BRAND = 'Shiseido Professional';
const PLATFORM = 'Shopee';
const SALES_SHEET_ID = '1fFNZJTmtRWPHiuDYAXWD83tKJEZ9ll_uW2wn9T3JTVU';
const AUTO_HEADER = 'Auto source';
const AUTO_MARK = 'Auto: promo sheet';
const MAX_CHARS = 150;      // Shopee comment limit
// Longest text per cell that still fits its message (the sales sheet's Check column).
const ROOM = { voucher: 100, gift: 130, gifttiers: 130, storewide: 125 };

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Live Sales')
    .addItem('Update from promo sheet now', 'updateNow')
    .addToUi();
}

function setup() {
  ScriptApp.getProjectTriggers()
    .filter((t) => t.getHandlerFunction() === 'updateNow')
    .forEach((t) => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('updateNow').timeBased().everyHours(1).create();
  updateNow();
}

function updateNow() {
  const promo = SpreadsheetApp.openById(PROMO_SHEET_ID).getSheetByName(PROMO_TAB);
  if (!promo) throw new Error(`No "${PROMO_TAB}" tab in the promo sheet.`);
  const grid = promo.getDataRange().getDisplayValues();
  const hidden = grid.map((_, r) => promo.isRowHiddenByUser(r + 1));
  const result = readPromo(grid, hidden, new Date());
  writeSales(SpreadsheetApp.openById(SALES_SHEET_ID).getSheets()[0], result);
}

// ---- Reading the Mechanic tab -----------------------------------------------

/** grid: 2D array of cell text; hidden: which rows are hidden. Returns { everyday, sales: [{name,start,end,col}], notes }. */
function readPromo(grid, hidden, now) {
  const notes = [];
  // The brand cell, then the "Shopee" cell below it: labels sit under "Shopee", and
  // each column to its right, up to the first empty header, is one campaign.
  let br = -1, lc = -1;
  grid.forEach((row, r) => row.forEach((v, c) => { if (br < 0 && norm(v) === norm(BRAND)) { br = r; lc = c; } }));
  if (br < 0) throw new Error(`No "${BRAND}" cell in the ${PROMO_TAB} tab.`);
  let pr = br + 1;
  while (pr < grid.length && norm(grid[pr][lc]) !== norm(PLATFORM)) pr++;
  if (pr >= grid.length) throw new Error(`No "${PLATFORM}" cell under "${BRAND}" in the ${PROMO_TAB} tab.`);
  // The Shiseido part ends where the next brand starts: a label with "Shopee" under it.
  let bottom = pr + 1;
  while (bottom < grid.length && !(bottom + 1 < grid.length && norm(grid[bottom + 1][lc]) === norm(PLATFORM))) bottom++;

  let everyday = null;
  const sales = [];
  for (let c = lc + 1; c < grid[pr].length && String(grid[pr][c]).trim(); c++) {
    const head = String(grid[pr][c]).replace(/\s+/g, ' ').trim();
    const col = readColumn(grid, hidden, pr + 1, bottom, lc, c);
    if (/^bau\b/i.test(head)) { everyday = col; continue; }
    const kind = head.split('(')[0].trim();
    const inBrackets = (head.match(/\(([^)]*)\)/) || [])[1];
    const r = parseDateRange(inBrackets || head, now);
    if (!r) { notes.push(`couldn't read the dates "${head}"`); continue; }
    if (r.end < now) continue;            // already over
    sales.push({ name: saleName(inBrackets ? kind : '', r.start, r.end), start: r.start, end: r.end, col });
  }
  return { everyday, sales, notes };
}

/** One campaign column (rows from..to, labels in labelCol) -> facts and extra messages. */
function readColumn(grid, hidden, from, to, labelCol, c) {
  const facts = { voucher: '', winspend: '', winprize: '', gift: '', gifttiers: '', storewide: '' };
  const extra = [];
  const notes = [];
  const tiers = [];          // { amount, text }
  let flash = '', label = '';
  for (let r = from; r < to; r++) {
    if (hidden[r]) continue;
    label = String(grid[r][labelCol] || '').trim().toLowerCase() || label;   // merged label cells
    const lines = cleanLines(grid[r][c] || '');
    if (!label || !lines.length) continue;
    if (/live\s*flash/.test(label)) flash = lines.join(' + ');
    else if (/live\s*voucher/.test(label)) facts.voucher = lines.join(' + ');
    else if (/store\s*voucher|storewide\s*(discount|voucher)/.test(label)) readVouchers(lines, facts, extra);
    else if (/spend\s*(&|and)\s*win/.test(label)) readSpendWin(lines, facts, notes);
    else if (/live.*(gwp|gift)/.test(label)) readGifts(lines, facts, tiers, extra, ', live exclusive', notes);
    else if (/gwp|gift/.test(label)) readGifts(lines, facts, tiers, extra, '', notes);
    else if (/hero.*bundle|bundle/.test(label)) extra.push(...pack('✨ Sets to grab: ', lines.map(setItem), '!'));
    else if (/hero/.test(label)) extra.push(...pack("🔥 Today's picks: ", lines.map(setItem), '!'));
    else if (/other\s*promo|buy\s*more|flexi|exclusive\s*deal/.test(label)) extra.push(...pack('✨ ', lines, ' ✨'));
    else if (/giveaway/.test(label)) continue;
    else notes.push(`skipped row "${String(grid[r][labelCol]).trim() || label}" (unknown label)`);
  }
  if (flash) facts.voucher = facts.voucher ? `${facts.voucher} + ${flash}` : flash;
  // Spend tiers: as many as fit in Gift tiers, the rest as extra messages.
  tiers.sort((a, b) => a.amount - b.amount);
  const fit = [];
  for (const t of tiers) {
    if ([...fit, t.text].join('. ').length <= ROOM.gifttiers) fit.push(t.text);
    else extra.push(...pack('🎁 MORE GIFTS: ', [t.text], ', while stocks last!'));
  }
  facts.gifttiers = fit.join('. ');
  return { facts, extra, notes };
}

/** Store vouchers: as many as fit in the Storewide vouchers cell, the rest as extra messages. */
function readVouchers(lines, facts, extra) {
  let vouchers = [];
  for (const line of lines) {
    // A voucher for a set window, "(10 Nov 8pm - 11 Nov 2am)": left out once the window is over.
    const when = (line.match(/\(([^)]*\d[^)]*(?:-|–|to)[^)]*)\)/) || [])[1];
    const range = when && parseDateRange(when, new Date());
    if (range && range.end < new Date()) continue;
    vouchers.push(tidyVoucher(line.replace(/\s*\([^)]*\d[^)]*(?:-|–|to)[^)]*\)/, '')));
  }
  // "$5 off $30 for new buyers" + "$5 off $30 for followers" -> one voucher.
  const nb = vouchers.findIndex((v) => / for new buyers$/.test(v));
  const fo = vouchers.findIndex((v) => / for followers$/.test(v));
  if (nb >= 0 && fo >= 0 && vouchers[nb].replace(/ for new buyers$/, '') === vouchers[fo].replace(/ for followers$/, '')) {
    vouchers[nb] = vouchers[nb] + ' & followers';
    vouchers = vouchers.filter((_, i) => i !== fo);
  }
  const fit = [];
  while (vouchers.length && [...fit, vouchers[0]].join(', ').length <= ROOM.storewide) fit.push(vouchers.shift());
  facts.storewide = fit.join(', ');
  if (vouchers.length) extra.push(...pack('🛍️ MORE STOREWIDE VOUCHERS: ', vouchers, ''));
}

/**
 * Gift lines: "Any purchase get X - worth $8", "Min spend $88 get X - worth $14",
 * "Min spend $100 - 1 pc X - worth $22", "1. Min spend $90 - Free X worth $14".
 * A line like "First 10 orders starting from 4pm & 8pm" limits the next gift; a line
 * naming a range ("Timetic Range") starts gifts for that range only.
 */
function readGifts(lines, facts, tiers, extra, suffix, notes) {
  let limit = '', range = '', limitLeft = false, limitTier = '';
  const rangeGifts = [];
  for (let line of lines) {
    line = line.replace(/^\d+[.)]\s*/, '');
    const any = /^any\s+purchase/i.test(line) || /no min(imum)? spend/i.test(line);
    const min = line.match(/min(imum)?\.?\s*spend\s*(of\s*)?\$\s?(\d+)/i);
    if (!any && !min) {
      if (/first\s+\d+\s+orders?/i.test(line)) { limit = line.replace(/\s*starting\s*/i, ' ').replace(/[:\s]+$/, '').replace(/\s+/g, ' ').trim(); limitLeft = true; }
      else if (/\brange\b/i.test(line)) range = line.replace(/\s*range\s*$/i, '').trim();
      else if (!/while\s+stocks?\s+lasts?/i.test(line)) notes.push(`skipped gift line "${line}"`);
      continue;
    }
    const worth = (line.match(/worth\s*\$\s?([\d.]+)/i) || [])[1];
    let item = line.replace(/^(any\s+purchase|no\s+min(imum)?\s+spend|min(imum)?\.?\s*spend\s*(of\s*)?\$\s?\d+(\s+on\s+\w+)?)\s*[-–:]?\s*/i, '')
      .replace(/^(get|free)\s+/i, '').replace(/^free\s+/i, '').replace(/^1\s*pcs?\s+/i, '')
      .replace(/\s*[-–]?\s*\(?worth\s*\$\s?[\d.]+\)?/i, '').replace(/\s*\(?while stocks? lasts?\)?/i, '')
      .replace(/\s+with\s+no\s+min(imum)?\s+spend/i, '').replace(/\s+-\s*$/, '').trim();
    item = brand(item) + (worth ? ` (worth $${worth})` : '');
    if (range) {
      rangeGifts.push(any ? `any ${range} purchase gets ${item}` : `spend $${min[3]} on ${range} gets ${item}`);
    } else if (any) {
      const text = `${item} with any purchase${limit ? `, ${limit.charAt(0).toLowerCase()}${limit.slice(1)}` : ''}${suffix}`;
      if (!facts.gift && text.length <= ROOM.gift) facts.gift = text;
      else extra.push(...pack('🎁 FREE GIFT: ', [text], ', while stocks last!'));
    } else {
      tiers.push({ amount: Number(min[3]), text: `Spend $${min[3]}: ${item}${suffix}` });
      if (limitLeft) limitTier = limit;     // "First 50 orders" over the spend tiers below it
    }
    if (!limitTier) { limit = ''; limitLeft = false; }
  }
  if (rangeGifts.length) extra.push(...pack(`🎁 ${range} gifts: `, rangeGifts, '!'));
  if (limitTier) extra.push(`🎁 Our spend gifts are for the ${limitTier.toLowerCase()} only, so check out early!`);
}

/** "Spend $80 during live & comment order ID / ... to win Sublimic X (purple range) worth $14". */
function readSpendWin(lines, facts, notes) {
  const text = lines.join(' ');
  const spend = text.match(/spend\s*(min(imum)?\.?\s*)?\$\s?([\d,.]+)/i);
  const prize = text.match(/\bto\s+win\s+(.+?)(?:\s*$)/i);
  if (!spend || !prize) { notes.push(`couldn't read Spend & Win "${text}"`); return; }
  const worth = (prize[1].match(/worth\s*\$\s?([\d.]+)/i) || [])[1];
  const item = prize[1].replace(/\s*\((?![^)]*\$)[^)]*\)/g, '').replace(/\s*[-–]?\s*\(?worth\s*\$\s?[\d.]+\)?/i, '').trim();
  facts.winspend = `$${spend[3]}`;
  facts.winprize = brand(item) + (worth ? ` (worth $${worth})` : '');
}

/** "2. Oily Scalp Care Duo - Shampoo 250ml & Scalp Treatment 130g $73 [Worth $112]" -> "Oily Scalp Care Duo $73 (worth $112)". */
function setItem(line) {
  line = line.replace(/^\d+[.)]\s*/, '');
  const price = line.match(/\$\s?(\d+)\s*[\[(]\s*worth\s*\$\s?(\d+)\s*[\])]/i);
  const name = line.split(/\s+-\s+/)[0].trim();
  return price ? `${name} $${price[1]} (worth $${price[2]})` : name;
}

// ---- Writing the sales sheet -----------------------------------------------

function writeSales(sheet, result) {
  const data = sheet.getDataRange().getValues();
  const cellNotes = sheet.getDataRange().getNotes();
  const header = data[0].map((h) => String(h).trim().toLowerCase());
  const col = (re) => header.findIndex((h) => re.test(h));
  const C = {
    name: col(/sale name|^sale$/), start: col(/start/), end: col(/^end/), voucher: col(/live voucher/),
    winspend: col(/win.*(min|spend)/), winprize: col(/win.*prize/), gift: col(/free gift/), gifttiers: col(/gift tier/),
    storewide: col(/storewide/), extra: col(/extra/), check: col(/^check$/), auto: col(new RegExp('^' + AUTO_HEADER.toLowerCase() + '$')),
  };
  if (C.auto < 0) { C.auto = header.length; sheet.getRange(1, C.auto + 1).setValue(AUTO_HEADER).setFontWeight('bold'); }
  const tz = Session.getScriptTimeZone(), sheetTz = sheet.getParent().getSpreadsheetTimeZone();
  const stamp = Utilities.formatDate(new Date(), tz, 'd MMM HH:mm');
  const mark = (notes) => `${AUTO_MARK} · ${stamp}` + (notes.length ? ` · ⚠ ${notes.join('; ')}` : '');

  const fill = (r, block, isNew) => {
    for (const k of ['voucher', 'winspend', 'winprize', 'gift', 'gifttiers', 'storewide'])
      if (C[k] >= 0) sheet.getRange(r + 1, C[k] + 1).setValue(block.facts[k]);
    if (C.extra >= 0) {
      // Keep the team's own lines; replace the ones this script wrote last time. A row the
      // script takes over for the first time has its extra messages replaced in full.
      const cell = sheet.getRange(r + 1, C.extra + 1);
      const before = isNew ? [] : String((data[r] || [])[C.extra] || '').split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
      const noteText = ((cellNotes[r] || [])[C.extra]) || '';
      const ours = noteText.startsWith('Auto lines:') ? JSON.parse(noteText.slice(11)) : null;
      const kept = ours ? before.filter((l) => !ours.includes(l)) : [];
      cell.setValue([...kept, ...block.extra].join('\n'));
      cell.setNote('Auto lines:' + JSON.stringify(block.extra));
    }
    sheet.getRange(r + 1, C.auto + 1).setValue(mark(block.notes));
  };

  // Everyday row: the one without dates.
  if (result.everyday) {
    const r = data.findIndex((row, i) => i > 0 && !String(row[C.start]).trim() && !String(row[C.end]).trim());
    if (r > 0) fill(r, result.everyday, !String(data[r][C.auto]).startsWith(AUTO_MARK));
  }

  // Sale rows: same dates, else the same name with overlapping dates. EXAMPLE rows
  // are never touched; later copies of a sale that this script added are removed.
  let rows = data.length;
  const extraRows = [];
  const keys = data.map((row) => [dateKey(row[C.start], sheetTz), dateKey(row[C.end], sheetTz)]);
  const used = new Set();
  for (const s of result.sales) {
    const start = dateKey(s.start, tz), end = dateKey(s.end, tz);
    const usable = (i) => i > 0 && !used.has(i) && !/^example/i.test(String(data[i][C.name])) && keys[i][0];
    let matches = [];
    for (let i = 1; i < data.length; i++) if (usable(i) && keys[i][0] === start && keys[i][1] === end) matches.push(i);
    if (!matches.length)
      for (let i = 1; i < data.length; i++)
        if (usable(i) && norm(data[i][C.name]) === norm(s.name) && keys[i][0] <= end && keys[i][1] >= start) matches.push(i);
    const r = matches.length ? matches[0] : rows++;
    used.add(r);
    matches.slice(1).filter((i) => String(data[i][C.auto]).startsWith(AUTO_MARK)).forEach((i) => { used.add(i); extraRows.push(i); });
    sheet.getRange(r + 1, C.name + 1).setValue(s.name);
    sheet.getRange(r + 1, C.start + 1).setValue(start);
    sheet.getRange(r + 1, C.end + 1).setValue(end);
    fill(r, s.col, r >= data.length || !String(data[r][C.auto]).startsWith(AUTO_MARK));
    if (C.check >= 0 && r >= 2 && !sheet.getRange(r + 1, C.check + 1).getFormula())
      sheet.getRange(r, C.check + 1).copyTo(sheet.getRange(r + 1, C.check + 1));
  }
  // Upcoming sale rows the promo sheet doesn't list are removed, so the plugin never
  // posts a sale the promo sheet doesn't have. Rows that have started, the Everyday
  // row and EXAMPLE rows stay. Skipped while any dates in the promo sheet can't be read.
  const removed = [];
  if (!result.notes.some((n) => /couldn't read the dates/.test(n))) {
    const nowKey = Utilities.formatDate(new Date(), sheetTz, 'yyyy-MM-dd HH:mm');
    for (let i = 1; i < data.length; i++)
      if (!used.has(i) && keys[i][0] && keys[i][0] > nowKey && !/^example/i.test(String(data[i][C.name]))) {
        extraRows.push(i);
        removed.push(`${data[i][C.name]} ${keys[i][0].slice(0, 10)}`);
      }
  }
  extraRows.sort((a, b) => b - a).forEach((i) => sheet.deleteRow(i + 1));   // bottom-up
  const headerNotes = [...result.notes, ...(removed.length ? [`removed rows not in the promo sheet: ${removed.join(', ')}`] : [])];
  sheet.getRange(1, C.auto + 1).setNote(headerNotes.length ? `${stamp}: ${headerNotes.join('; ')}` : '');
}

// ---- Helpers (no Google services: also tested outside Apps Script) ----------

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];

/** "11 Dec 6pm -14 Dec", "14th - 17th Dec", "24th Nov 8pm to 30th Nov" -> {start, end}. */
function parseDateRange(text, now) {
  const parts = String(text || '').split(/\s*(?:-|–|—|\bto\b|\buntil\b)\s*/i).filter(Boolean);
  if (parts.length !== 2) return null;
  const read = (s) => {
    const d = s.match(/(\d{1,2})(st|nd|rd|th)?\b(?!\s*(?::|am|pm))/i);
    const m = s.match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b/i);
    const t = s.match(/\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b/i) || s.match(/\b(\d{1,2}):(\d{2})\b/);
    return { day: d && Number(d[1]), month: m ? MONTHS.indexOf(m[1].toLowerCase()) : -1, time: t };
  };
  const a = read(parts[0]), b = read(parts[1]);
  if (!a.day || !b.day) return null;
  if (a.month < 0) a.month = b.month;
  if (b.month < 0) b.month = a.month;
  if (a.month < 0) return null;
  let year = now.getFullYear();
  if (a.month - now.getMonth() > 6) year--; else if (now.getMonth() - a.month > 6) year++;
  const at = (p, y, endOfDay) => {
    let h = endOfDay ? 23 : 0, min = endOfDay ? 59 : 0;
    if (p.time) {
      h = Number(p.time[1]); min = Number(p.time[2] || 0);
      if (/pm/i.test(p.time[3] || '') && h < 12) h += 12;
      if (/am/i.test(p.time[3] || '') && h === 12) h = 0;
    }
    const day = Math.min(p.day, new Date(y, p.month + 1, 0).getDate());   // "30th" in February
    return new Date(y, p.month, day, h, min);
  };
  const start = at(a, year, false);
  const end = at(b, b.month < a.month ? year + 1 : year, true);
  return end > start ? { start, end } : null;
}

/** "Payday" -> "Payday Sale"; "Mid-month" -> "Mid-Month Sale"; a range over 12 Dec -> "12.12 Sale". */
function saleName(kind, start, end) {
  if (/payday/i.test(kind)) return 'Payday Sale';
  if (/mid[\s-]*month/i.test(kind)) return 'Mid-Month Sale';
  for (let d = new Date(start.getFullYear(), start.getMonth(), start.getDate()); d <= end; d.setDate(d.getDate() + 1))
    if (d.getDate() === d.getMonth() + 1) return `${d.getMonth() + 1}.${d.getMonth() + 1} Sale`;
  return kind ? kind.replace(/\b\w/g, (x) => x.toUpperCase()) + ' Sale' : 'Sale';
}

/** Cell text -> lines without list markers, notes in brackets or empty values. */
function cleanLines(text) {
  return String(text).replace(/[\u2060\u200b]/g, '').split(/\r?\n/)
    .map((l) => l.replace(/^[\s\-–•*]+/, '')
      .replace(/\s*\((?=[^)]*\b(collect|only starts|rmb|remember|shout)\b)[^)]*\)/gi, '').trim())
    .map((l) => l.replace(/^\d+(?:[.)]\s*|\s+)(?=[A-Za-z])/, '').trim())  // "1. ", "2)", "5 " list numbers, not "12% off"
    .filter((l) => l && !/^(n\/?a|-|\d+[.)]?)$/i.test(l) && !/^\([^)]*\)$/.test(l) && !/^https?:\/\//i.test(l));
}

/** "11% off min spend $90 capped $10" -> "11% off min spend $90 (capped $10)"; buyer/follower labels in words. */
function tidyVoucher(s) {
  return s.replace(/(\$\d+)\s+MS\b/, '$1').replace(/,?\s*capped\s+(\$\d+)/i, ' (capped $1)')
    .replace(/\s*-\s*always on\s*$/i, '')
    .replace(/\s*\(new buyer voucher\)/i, ' for new buyers')
    .replace(/\s*\(follower voucher\)/i, ' for followers')
    .replace(/\s+/g, ' ').trim();
}

/** "Sublimic" as the brand writes it. */
function brand(s) {
  return s.replace(/\bsublimic\b/gi, 'SUBLIMIC').replace(/\btimetic\b/gi, 'TIMETIC').replace(/\s+/g, ' ').trim();
}

/** Items into as few chat messages as fit, each "prefix item, item, ...suffix". */
function pack(prefix, items, suffix) {
  const out = [];
  let cur = [];
  const text = (list) => prefix + list.join(', ') + suffix;
  for (const item of items) {
    if (cur.length && text([...cur, item]).length > MAX_CHARS) { out.push(text(cur)); cur = []; }
    cur.push(item);
  }
  if (cur.length) out.push(text(cur));
  return out;
}

function norm(s) {
  return String(s || '').toLowerCase().replace(/[^a-z0-9]/g, '');
}

/**
 * A date as "yyyy-MM-dd HH:mm" text. A Date is written out in the given time zone;
 * text typed in the sheet ("2026-12-11 20:00", "11/12/2026 20:00:00") is reread as is.
 */
function dateKey(value, tz) {
  if (value instanceof Date) return Utilities.formatDate(value, tz, 'yyyy-MM-dd HH:mm');
  const s = String(value || '').trim();
  const pad = (n) => String(n).padStart(2, '0');
  let m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})(?:[ T](\d{1,2}):(\d{2}))?/);
  if (m) return `${m[1]}-${pad(m[2])}-${pad(m[3])} ${pad(m[4] || 0)}:${pad(m[5] || 0)}`;
  m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})(?:\s+(\d{1,2}):(\d{2}))?/);   // day first, as in Singapore
  if (m) return `${m[3]}-${pad(m[2])}-${pad(m[1])} ${pad(m[4] || 0)}:${pad(m[5] || 0)}`;
  return s;
}
