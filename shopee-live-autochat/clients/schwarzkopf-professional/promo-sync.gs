/**
 * Schwarzkopf Professional | Shopee Live Sales: auto-update from the "SKP Promo" tab of
 * the Schwarzkopf Professional (SKP) - Product Summary sheet.
 *
 * Every hour this reads the SKP Promo tab, block by block (a block starts at a row
 * whose column B says "Mechanics"), and writes:
 *  - the BAU block into the Everyday row,
 *  - each dated line of a block's period, e.g. "1.1. (31 dec - 3 jan)",
 *    "Mid-month (14th - 17th jan)", "Payday (24th - 27th jan)", into a sale row for
 *    those dates (days without a month count for this month and next month).
 * Inside a block, lines under "Mid Month:" or "Payday:", or under a heading that says
 * "PAYDAY ONLY" or "MID MONTH ONLY", go only to that sale. Sales already over are left
 * alone. A sale row is the same sale when it has the same dates, or the same name and
 * overlapping dates. Upcoming sale rows that the promo sheet doesn't list are removed
 * (rows that have started, the Everyday row and EXAMPLE rows stay). The plugin then
 * reads the sales sheet as usual.
 *
 * Extra messages: lines this script writes are remembered in a note on that cell and
 * replaced on each run; lines the team adds themselves are kept.
 *
 * Setup (once): in the sales sheet, Extensions > Apps Script, paste this file over the
 * empty Code.gs, save, pick "setup" in the function list, click Run and allow access.
 * After that it runs by itself every hour. To update straight away, use the sheet's
 * "Live Sales" menu > Update from promo sheet now.
 *
 * What the team keeps the same in the SKP Promo tab:
 *  - "Mechanics" in column B of each block's first row;
 *  - the period in column A: a name with dates in brackets, or "BAU";
 *  - the labels in column B (Live vouchers, Live Gift with Purchase (GWP), Live Spend &
 *    Win, Heroes to push (Bundles), Exclusive Sets, Other promo(s), Storewide ...) and
 *    the details in column C;
 *  - in the Storewide cell, a "Storewide Discount:" list and a "Storewide GWP:" list,
 *    with "No min spend get ..." / "Min spend $X get ..." lines.
 * Column D (host notes) and the notes further down column A are not read. Anything it
 * can't read is listed in the sales sheet's "Auto source" column.
 */

const PROMO_SHEET_ID = '1xljZ8R0w4n-G7RWLek7VNcVKzAZ9u3ep0cRmURBjvzQ';
const PROMO_TAB = 'SKP Promo';
const SALES_SHEET_ID = '1kxcTD1KU_g13m9p8S4BxmmUTpVA51oxnfWbkH8b26NA';
const AUTO_HEADER = 'Auto source';
const AUTO_MARK = 'Auto: promo sheet';
const MAX_CHARS = 150;      // Shopee comment limit
// Longest text per cell that still fits its message (the sales sheet's Check column).
const ROOM = { voucher: 100, gift: 100, gifttiers: 125, storewide: 125 };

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
  const result = readPromo(promo.getDataRange().getDisplayValues(), new Date());
  writeSales(SpreadsheetApp.openById(SALES_SHEET_ID).getSheets()[0], result);
}

// ---- Reading the SKP Promo tab -----------------------------------------------

/** grid: 2D array of cell text. Returns { everyday, sales: [{name,start,end,col}], notes }. */
function readPromo(grid, now) {
  const notes = [];
  const heads = [];
  grid.forEach((row, r) => { if (/^\s*mechanics\s*$/i.test(row[1] || '')) heads.push(r); });
  if (!heads.length) throw new Error(`No "Mechanics" rows in the ${PROMO_TAB} tab.`);
  let everyday = null;
  const sales = [];
  heads.forEach((top, i) => {
    const bottom = i + 1 < heads.length ? heads[i + 1] : grid.length;
    // The block's period: the first text in column A below its "Mechanics" row.
    let period = '';
    for (let r = top + 1; r < bottom && !period; r++) period = (grid[r][0] || '').trim();
    if (!period) period = (grid[top][0] || '').trim();
    if (/^bau\b/i.test(period)) { everyday = readBlock(grid, top + 1, bottom, 'bau'); return; }
    for (const line of period.split(/\r?\n/).map((l) => l.replace(/^[\s\-–•*]+/, '').replace(/[,;.\s]+$/, '').trim()).filter(Boolean)) {
      const kind = line.split('(')[0].trim();
      const inBrackets = (line.match(/\(([^)]*)\)/) || [])[1];
      const ranges = [];
      if (inBrackets && !/[a-z]{3}/i.test(inBrackets.replace(/st|nd|rd|th|am|pm/gi, ''))) {
        // Days without a month: this month and next month.
        for (const m of [now.getMonth(), now.getMonth() + 1]) {
          const r = parseDateRange(`${inBrackets} ${MONTHS[m % 12]}`, now);
          if (r) ranges.push(r);
        }
      } else {
        const r = parseDateRange(inBrackets || line, now);
        if (r) ranges.push(r);
      }
      if (!ranges.length) { notes.push(`couldn't read the dates "${line}"`); continue; }
      const col = readBlock(grid, top + 1, bottom, kindOf(kind));
      for (const r of ranges) {
        if (r.end < now) continue;          // already over
        sales.push({ name: saleName(inBrackets ? kind : '', r.start, r.end), start: r.start, end: r.end, col });
      }
    }
  });
  return { everyday, sales, notes };
}

/** "Mid-month" -> 'midmonth', "Payday" -> 'payday', anything else -> ''. */
function kindOf(text) {
  return /payday/i.test(text) ? 'payday' : /mid[\s-]*month/i.test(text) ? 'midmonth' : '';
}

/**
 * The lines of a cell that apply to this kind of sale. A heading "Mid Month:" or
 * "Payday:" (or one saying "PAYDAY ONLY" / "MID MONTH ONLY") limits the lines under it
 * to that sale, up to the next heading. The "Mid Month:"/"Payday:" headings themselves
 * are dropped.
 */
function forKind(lines, kind) {
  const out = [];
  let scope = '';
  for (const line of lines) {
    // Section headings ("Storewide GWP (PAYDAY ONLY):", "Payday:") set the scope; small
    // headings inside a section ("While stock last:") keep it.
    if (/:\s*$/.test(line) && /storewide|voucher|discount|gwp|gift|mid[\s-]*month|payday/i.test(line)) {
      scope = /^(mid[\s-]*month|payday)\s*:$/i.test(line) || /\bonly\b/i.test(line) ? kindOf(line) : '';
      if (/^(mid[\s-]*month|payday)\s*:$/i.test(line)) continue;
    }
    if (!scope || scope === kind) out.push(line);
  }
  return out;
}

/** One block (rows from..to) -> facts and extra messages for one kind of sale. */
function readBlock(grid, from, to, kind) {
  const facts = { voucher: '', winspend: '', winprize: '', gift: '', gifttiers: '', storewide: '' };
  const extra = [];
  const notes = [];
  const tiers = [];          // { amount, text }
  let flash = '';
  for (let r = from; r < to; r++) {
    const label = (grid[r][1] || '').trim().toLowerCase();
    const lines = forKind(cleanLines(grid[r][2] || ''), kind);
    if (!label || !lines.length) continue;
    if (/live\s*flash/.test(label)) flash = lines.join(' + ');
    else if (/live\s*voucher/.test(label)) facts.voucher = lines.join(' + ');
    else if (/spend\s*(&|and)\s*win/.test(label)) readSpendWin(lines, facts, notes);
    else if (/hero/.test(label)) extra.push(...pack('🔥 Bundles to grab: ', lines.map(setItem), '!'));
    else if (/exclusive\s*set|bundle/.test(label)) extra.push(...pack('✨ Exclusive sets: ', lines.map(setItem), '!'));
    else if (/other\s*promo|flexi|combo/.test(label)) extra.push(...lines.map(otherPromo));
    else if (/storewide|store\s*promo/.test(label)) readStorewide(lines, facts, tiers, extra, notes);
    else if (/gwp|gift/.test(label)) readGifts(lines, facts, tiers, extra, '', notes);
    else notes.push(`skipped row "${grid[r][1].trim()}" (unknown label)`);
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

/** "Storewide Promotion": a Vouchers list, then GWP lists (with a Timetic part). */
function readStorewide(lines, facts, tiers, extra, notes) {
  let section = '';
  const vouchers = [], gifts = [];
  for (const line of lines) {
    if (/^(storewide\s*|store\s*)?(vouchers?|discounts?)\b[^:]*:?$/i.test(line)) { section = 'v'; continue; }
    if (/^(storewide\s*|store\s*)?gwp\b[^:]*:?$/i.test(line)) { section = 'g'; continue; }
    if (section === 'v') {
      // A voucher for a set window, "(11 Dec 8pm - 12 Dec 2am)": left out once the window is over.
      const when = (line.match(/\(([^)]*\d[^)]*(?:-|–|to)[^)]*)\)/) || [])[1];
      const range = when && parseDateRange(when, new Date());
      if (range && range.end < new Date()) continue;
      vouchers.push(tidyVoucher(line));
    }
    else gifts.push(line);
  }
  // As many as fit in the Storewide vouchers cell, the rest as extra messages.
  const fit = [];
  while (vouchers.length && [...fit, vouchers[0]].join(', ').length <= ROOM.storewide) fit.push(vouchers.shift());
  facts.storewide = fit.join(', ');
  if (vouchers.length) extra.push(...pack('🛍️ MORE STOREWIDE VOUCHERS: ', vouchers, ''));
  readGifts(gifts, facts, tiers, extra, '', notes);
}

/**
 * Gift lines: "Any purchase get X - worth $8", "Min spend $88 get X - worth $14",
 * "Min spend $100 - 1 pc X - worth $22", "1. Min spend $90 - Free X worth $14".
 * A line like "First 10 orders starting from 4pm & 8pm" limits the next gift; a line
 * naming a range ("Timetic Range") starts gifts for that range only.
 */
function readGifts(lines, facts, tiers, extra, suffix, notes) {
  let limit = '', range = '';
  const rangeGifts = [];
  for (let line of lines) {
    line = line.replace(/^\d+[.)]\s*/, '');
    const buy = line.match(/^buy\s+any\s+(\w+?)s?\s+get\s+(.+)$/i);       // "Buy any Bundles get 1 OSiS Pouch"
    if (buy) { tiers.push({ amount: 0, text: `Any ${buy[1].toLowerCase()}: ${brand(buy[2])}` }); limit = ''; continue; }
    const any = /^any\s+purchase/i.test(line) || /no min(imum)? spend/i.test(line);
    const min = line.match(/min(imum)?\.?\s*spend\s*(of\s*)?\$\s?(\d+)/i);
    if (!any && !min) {
      if (/first\s+\d+\s+orders?/i.test(line)) limit = line.replace(/\s*starting\s*/i, ' ').replace(/\s*\((every\s*day|daily)\)/i, '').replace(/[:\s]+$/, '').replace(/\s+/g, ' ').trim();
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
    }
    limit = '';
  }
  if (rangeGifts.length) extra.push(...pack(`🎁 ${range} gifts: `, rangeGifts, '!'));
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
      .replace(/\s*\((?=[^)]*\b(collect|only starts|rmb|remember|shout|always on)\b)[^)]*\)/gi, '').trim())
    .filter((l) => l && !/^(n\/?a|-)$/i.test(l) && !/^\([^)]*\)$/.test(l));
}

/** "12% off min spend $40, capped $5" / "20% off , $25 min spend , $5 discount cap" -> "... (capped $5)"; buyer/follower labels in words. */
function tidyVoucher(s) {
  return s.replace(/\s*,\s*/g, ', ').replace(/(\$\d+)\s+min(imum)?\s+spend/i, 'min spend $1')
    .replace(/,?\s*(\$\d+)\s+discount\s+cap/i, ', capped $1').replace(/off,\s*min/i, 'off min')
    .replace(/,?\s*capped\s+(\$\d+)/i, ' (capped $1)')
    .replace(/\s*-\s*always on\s*$/i, '')
    .replace(/\s*\(new buyer voucher\)/i, ' for new buyers')
    .replace(/\s*\(follower voucher\)/i, ' for followers')
    .replace(/\s+/g, ' ').trim();
}

/** Product names as the brand writes them. */
function brand(s) {
  return s.replace(/\bosis\b/gi, 'OSiS').replace(/\s+/g, ' ').trim();
}

/** "Flexi Combo: Buy any two items get 5% off (ala carte only)" -> "Buy any two items, get 5% off (ala carte only) ✨". */
function otherPromo(line) {
  return line.replace(/^flexi\s*combo\s*:\s*/i, '').replace(/^buy\s+any\b/i, 'Buy any').replace(/\s+get\s+/i, ', get ')
    .replace(/\bOFF\b/g, 'off').replace(/\bSingle item\b/gi, 'single items').replace(/\s+/g, ' ').trim() + ' ✨';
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
