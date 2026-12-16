/**
 * LYCOCELLE | Shopee Live Sales: auto-update from the promo sheet.
 *
 * Every hour this reads the Shopee column of the promo sheet's "Mechanic" tab and
 * writes the current campaign into the sales sheet as one sale row (dates, vouchers,
 * gifts, deals), which the Shopee Live Auto Chat plugin then reads as usual.
 *
 * Setup (once): in the sales sheet, Extensions > Apps Script, paste this file over the
 * empty Code.gs, save, pick "setup" in the function list, click Run and allow access.
 * After that it runs by itself every hour. To update straight away, use the sheet's
 * "Live Sales" menu > Update from promo sheet now.
 *
 * What the team keeps the same in the Mechanic tab:
 *  - a "Shopee" cell with the campaign dates next to it, e.g. "5-20th Dec" or
 *    "24 Nov 8PM - 27 Nov";
 *  - the labels in column B (Live Vouchers, Store Vouchers, Live GwP, Live Flash,
 *    Live Special Deals, Heroes to push (Singles), Heroes to push (Bundles),
 *    Spend & Win), with the details in the Shopee column;
 *  - offers written the way they should read on stream (the wording is copied as is).
 * Anything it can't read is listed in the sales sheet's "Auto source" column.
 */

const PROMO_SHEET_ID = '1AyHHkqnt30mXEjGmpssgVtnyBxq5k_rci35XSjo62g0';
const PROMO_TAB = 'Mechanic';
const PLATFORM = 'Shopee';
const SALES_SHEET_ID = '1bQCTXGHOCM9e1tZ3TtxicCInplMMMzOU9PRqCIQkRuo';
const AUTO_HEADER = 'Auto source';
const AUTO_MARK = 'Auto: promo sheet';
const MAX_CHARS = 150; // Shopee comment limit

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
  const campaign = readCampaign(promo.getDataRange().getDisplayValues(), new Date());
  writeCampaign(SpreadsheetApp.openById(SALES_SHEET_ID).getSheets()[0], campaign);
}

// ---- Reading the promo sheet ------------------------------------------------

/** grid: 2D array of cell text. Returns { name, start, end, facts, notes }. */
function readCampaign(grid, now) {
  const notes = [];
  // Find the platform cell. Either the dates are to its right (label in column B,
  // dates in C), or the platform is a column header and the details sit under it.
  let pr = -1, pc = -1;
  grid.forEach((row, r) => row.forEach((v, c) => { if (pr < 0 && norm(v) === norm(PLATFORM)) { pr = r; pc = c; } }));
  if (pr < 0) throw new Error(`No "${PLATFORM}" cell in the ${PROMO_TAB} tab.`);
  const labelCol = pc;                    // labels sit in the same column as "Shopee"
  const valueCol = pc + 1;                // details in the next column
  const range = parseDateRange(grid[pr][valueCol], now);
  if (!range) notes.push(`couldn't read the dates "${grid[pr][valueCol]}"`);

  const facts = { voucher: '', winspend: '', winprize: '', gift: '', gifttiers: '', storewide: '', extra: [] };
  for (let r = pr + 1; r < grid.length; r++) {
    const label = (grid[r][labelCol] || '').trim();
    const value = cleanLines(grid[r][valueCol] || '');
    if (!label || !value.length) continue;
    const l = label.toLowerCase();
    if (/live\s*voucher/.test(l)) facts.voucher = joinList(value);
    else if (/store\s*voucher|storewide/.test(l)) facts.storewide = joinList(value);
    else if (/gw?p|gift/.test(l)) readGifts(value, facts, notes);
    else if (/spend\s*(&|and)\s*win/.test(l)) readSpendWin(value, facts, notes);
    else if (/live\s*flash/.test(l)) facts.extra.push(`⚡ LIVE FLASH: ${joinList(value)}, only while we're live!`);
    else if (/special\s*deal/.test(l)) facts.extra.push(...pack('✨ Live-only deals: ', value, '!'));
    else if (/hero.*single/.test(l)) facts.extra.push(...pack("🔥 Today's picks: ", value, '!'));
    else if (/hero.*bundle|bundle/.test(l)) facts.extra.push(...pack('🎁 Bundles: ', value, '!'));
    else if (/coin/.test(l)) continue;     // internal budget, not for viewers
    else notes.push(`skipped "${label}" (unknown label)`);
  }
  return { name: range ? saleName(range.start, range.end) : '', start: range && range.start, end: range && range.end, facts, notes };
}

/** Free gifts: "No Min Spend / Get X / Min Spend $50 / Get Y". */
function readGifts(lines, facts, notes) {
  let cond = null;
  const tiers = [];
  for (const line of lines) {
    const any = /^(no min(imum)? spend|any purchase|with any purchase)$/i.test(line);
    const min = line.match(/^min(imum)?\.?\s*spend\s*(of\s*)?(\$\s?[\d,.]+)/i);
    if (any) cond = 'any';
    else if (min) cond = min[3].replace(/\s/g, '');
    else {
      const item = tidyGift(line.replace(/^(get|free)\s+/i, ''));
      if (cond === 'any') facts.gift = facts.gift ? `${facts.gift} + ${item}` : `${item} with any purchase`;
      else if (cond) tiers.push(`Spend ${cond}: ${item}`);
      else notes.push(`gift without a spend condition: "${line}"`);
    }
  }
  if (facts.gift && !/with any purchase$/.test(facts.gift)) facts.gift += ' with any purchase';
  facts.gifttiers = tiers.join('. ');
}

/** "Spend $50 & comment order ID to win X" -> $50 and X. */
function readSpendWin(lines, facts, notes) {
  const text = lines.join(' ');
  const spend = text.match(/spend\s*(min(imum)?\s*)?(\$\s?[\d,.]+)/i);
  const prize = text.match(/win\s+(an?\s+|the\s+)?(.+?)(\s*\(|\.|!|$)/i);
  if (spend && prize) { facts.winspend = spend[3].replace(/\s/g, ''); facts.winprize = prize[2].trim(); }
  else notes.push(`couldn't read Spend & Win "${text}"`);
}

// ---- Writing the sales sheet -----------------------------------------------

function writeCampaign(sheet, c) {
  const data = sheet.getDataRange().getValues();
  const header = data[0].map((h) => String(h).trim().toLowerCase());
  const col = (re) => header.findIndex((h) => re.test(h));
  const C = {
    name: col(/sale name|^sale$/), start: col(/start/), end: col(/^end/), voucher: col(/live voucher/),
    winspend: col(/win.*(min|spend)/), winprize: col(/win.*prize/), gift: col(/free gift/), gifttiers: col(/gift tier/),
    storewide: col(/storewide/), extra: col(/extra/), check: col(/^check$/), auto: col(new RegExp('^' + AUTO_HEADER.toLowerCase() + '$')),
  };
  if (C.auto < 0) { C.auto = header.length; sheet.getRange(1, C.auto + 1).setValue(AUTO_HEADER).setFontWeight('bold'); }
  const stamp = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'd MMM HH:mm');
  if (!c.start) { // dates unreadable: say so on the header row's note and stop
    sheet.getRange(1, C.auto + 1).setNote(`${stamp}: not updated, ${c.notes.join('; ')}`);
    return;
  }
  // The row for these dates, matched by the dates as written ("2026-12-05 00:00") so
  // the sheet's and the script's time zones can't make the same dates look different.
  // A team row with the same dates is taken over, so the campaign isn't listed twice;
  // later copies this script added are removed. EXAMPLE rows are never touched.
  const tz = Session.getScriptTimeZone(), sheetTz = sheet.getParent().getSpreadsheetTimeZone();
  const start = dateKey(c.start, tz), end = dateKey(c.end, tz);
  const matches = [];
  for (let r = 1; r < data.length; r++)
    if (dateKey(data[r][C.start], sheetTz) === start && dateKey(data[r][C.end], sheetTz) === end
      && !/^example/i.test(String(data[r][C.name]))) matches.push(r);
  const row = matches.length ? matches[0] : data.length;   // new campaign: add a row at the end
  const extra = matches.slice(1).filter((r) => String(data[r][C.auto]).startsWith(AUTO_MARK));

  const set = (key, value) => { if (C[key] >= 0) sheet.getRange(row + 1, C[key] + 1).setValue(value); };
  set('name', c.name);
  set('start', Utilities.formatDate(c.start, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
  set('end', Utilities.formatDate(c.end, Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'));
  for (const k of ['voucher', 'winspend', 'winprize', 'gift', 'gifttiers', 'storewide']) set(k, c.facts[k]);
  set('extra', c.facts.extra.join('\n'));
  set('auto', `${AUTO_MARK} · ${stamp}` + (c.notes.length ? ` · ⚠ ${c.notes.join('; ')}` : ''));
  // Give a new row the same Check formula as the row above it.
  if (C.check >= 0 && row >= 2 && !sheet.getRange(row + 1, C.check + 1).getFormula()) {
    sheet.getRange(row, C.check + 1).copyTo(sheet.getRange(row + 1, C.check + 1));
  }
  extra.reverse().forEach((r) => sheet.deleteRow(r + 1));   // bottom-up, so row numbers stay right
}

// ---- Helpers (no Google services: also tested outside Apps Script) ----------

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];

/** "5-20th Dec", "24 Nov 8PM - 27 Nov", "10th Dec 8pm to 15th Dec" -> {start, end}. */
function parseDateRange(text, now) {
  const parts = String(text || '').split(/\s*(?:-|–|—|\bto\b|\buntil\b)\s*/i).filter(Boolean);
  if (parts.length !== 2) return null;
  const read = (s) => {
    const d = s.match(/(\d{1,2})(st|nd|rd|th)?\b/);
    const m = s.match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b/i);
    const t = s.match(/\b(\d{1,2})(?::(\d{2}))?\s*(am|pm)\b/i) || s.match(/\b(\d{1,2}):(\d{2})\b/);
    return { day: d && Number(d[1]), month: m ? MONTHS.indexOf(m[1].toLowerCase()) : -1, time: t };
  };
  const a = read(parts[0]), b = read(parts[1]);
  if (!a.day || !b.day) return null;
  if (a.month < 0) a.month = b.month;
  if (b.month < 0) b.month = a.month;
  if (a.month < 0) return null;
  // The campaign is this year, unless that would put it more than ~6 months away.
  let year = now.getFullYear();
  if (a.month - now.getMonth() > 6) year--; else if (now.getMonth() - a.month > 6) year++;
  const at = (p, y, endOfDay) => {
    let h = endOfDay ? 23 : 0, min = endOfDay ? 59 : 0;
    if (p.time) {
      h = Number(p.time[1]); min = Number(p.time[2] || 0);
      if (/pm/i.test(p.time[3] || '') && h < 12) h += 12;
      if (/am/i.test(p.time[3] || '') && h === 12) h = 0;
    }
    return new Date(y, p.month, p.day, h, min);
  };
  const start = at(a, year, false);
  const end = at(b, b.month < a.month ? year + 1 : year, true);
  return end > start ? { start, end } : null;
}

/** "12.12 Sale" when the range covers the double day, else Payday / Mid-Month / Sale. */
function saleName(start, end) {
  const covers = (day) => {
    for (let d = new Date(start.getFullYear(), start.getMonth(), start.getDate()); d <= end; d.setDate(d.getDate() + 1))
      if (d.getDate() === day(d)) return true;
    return false;
  };
  if (covers((d) => d.getMonth() + 1)) return `${end.getMonth() + 1}.${end.getMonth() + 1} Sale`;
  if (covers(() => 25)) return 'Payday Sale';
  if (covers(() => 15)) return 'Mid-Month Sale';
  return 'Sale';
}

/** Cell text -> lines, without links, bullets or link titles. */
function cleanLines(text) {
  return String(text).split(/\r?\n|\s+\/\s+/)
    .map((l) => l.replace(/^[\s\-–•*]+/, '').trim())
    .filter((l) => l && !/^https?:\/\//i.test(l) && !/\|\s*shopee/i.test(l));
}

function joinList(lines) {
  return lines.join(', ').replace(/\s+/g, ' ');
}

/** "X (random scent) & Y (random scent)" -> "X & Y (random scents)"; "*4pcs" -> "x4". */
function tidyGift(s) {
  s = s.replace(/\s*\*\s*(\d+)\s*pcs?\b/gi, ' x$1').replace(/\s+/g, ' ').trim();
  const random = (s.match(/\(random scents?\)/gi) || []).length;
  if (random > 1) s = s.replace(/\s*\(random scents?\)/gi, '') + ' (random scents)';
  return s;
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
