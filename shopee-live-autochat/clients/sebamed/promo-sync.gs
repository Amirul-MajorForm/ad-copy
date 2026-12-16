/**
 * Sebamed | Shopee Live Sales: auto-update from the "Promo" tab of the
 * Sebamed Product Summary sheet.
 *
 * Every hour this reads the latest table in the Promo tab (the last row whose
 * first cell is "Campaign"), takes the Shopee part of each cell and writes:
 *  - BAU columns into the Everyday row,
 *  - every other column (Mid-Month, Payday, double digit...) into a sale row
 *    with its dates, added or updated by date.
 * The plugin then reads the sales sheet as usual.
 *
 * Setup (once): in the sales sheet, Extensions > Apps Script, paste this file over
 * the empty Code.gs, save, pick "setup" in the function list, click Run and allow
 * access. After that it runs by itself every hour. To update straight away, use
 * the sheet's "Live Sales" menu > Update from promo sheet now.
 *
 * What the team keeps the same in the Promo tab:
 *  - each period's dates in brackets in its column header, e.g.
 *    "double digit (11 Dec 8pm to 17th Dec 11:59pm)": update them when the period
 *    changes; columns whose dates have passed are skipped;
 *  - the row labels in column A (Live Flash, Live Voucher, Store Voucher, Spend and
 *    Win, GWP, Priority Products, Coins per live);
 *  - "Shopee:" / "TikTok:" labels when a cell differs by platform (a cell without
 *    labels counts for both);
 *  - notes for hosts start with "*" or "Note".
 * Anything it can't read is listed in the sales sheet's "Auto source" column.
 */

const PROMO_SHEET_ID = '1BXLQFx1DsiiCovDBEb4pdKhzsKUETG6OPQxDe4CB59I';
const PROMO_TAB = 'Promo';
const PLATFORM = 'shopee';
const SALES_SHEET_ID = '1pYZYJNktC6Nzf1Hw39Jb6zTQJDYaxs9EtAFQ-3FlQBE';
const AUTO_HEADER = 'Auto source';
const AUTO_MARK = 'Auto: promo sheet';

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

// ---- Reading the Promo tab --------------------------------------------------

/** grid: 2D array of cell text. Returns { everyday, sales: [{name,start,end,facts,notes}], notes }. */
function readPromo(grid, now) {
  const notes = [];
  let top = -1;
  grid.forEach((row, r) => { if (/^\s*campaign\s*$/i.test(row[0] || '')) top = r; });
  if (top < 0) throw new Error('No "Campaign" row in the Promo tab.');
  let bottom = top + 1;
  while (bottom < grid.length && (grid[bottom][0] || '').trim() && !/^\s*campaign\s*$/i.test(grid[bottom][0])) bottom++;

  const bau = [], sales = [];
  for (let c = 1; c < grid[top].length; c++) {
    const header = (grid[top][c] || '').trim();
    if (!header) continue;
    const kind = header.split('(')[0].trim();
    const inBrackets = (header.match(/\(([^)]*)\)/) || [])[1] || '';
    const ranges = inBrackets.split(/,|\n/).map((s) => s.trim()).filter(Boolean)
      .map((s) => parseDateRange(s, now)).filter(Boolean);
    const col = readColumn(grid, top + 1, bottom, c);
    if (/^bau\b/i.test(kind)) { bau.push({ ranges, col }); continue; }
    if (!ranges.length) { notes.push(`"${kind}": no dates in the header`); continue; }
    for (const r of ranges) {
      if (r.end < now) continue;            // already over
      sales.push({ name: saleName(kind, r.start, r.end), start: r.start, end: r.end, facts: col.facts, notes: col.notes });
    }
  }
  // Everyday: the BAU column running now, else the one that started most recently.
  const started = (b) => Math.max(0, ...b.ranges.filter((r) => r.start <= now).map((r) => +r.start));
  const current = bau.find((b) => b.ranges.some((r) => r.start <= now && now <= r.end))
    || bau.slice().sort((a, b) => started(b) - started(a))[0];
  return { everyday: current ? current.col : null, sales, notes };
}

/** One column of the table -> facts for the plugin. */
function readColumn(grid, from, to, c) {
  const facts = { voucher: '', winspend: '', winprize: '', gift: '', gifttiers: '', storewide: '' };
  const notes = [];
  for (let r = from; r < to; r++) {
    const label = (grid[r][0] || '').trim().toLowerCase();
    const lines = shopeeLines(grid[r][c] || '');
    if (!label) continue;
    if (/priority|coin|live flash/.test(label)) continue;   // internal, or covered by the fixed Live Flash message
    if (/live\s*voucher/.test(label)) facts.voucher = list(lines);
    else if (/store\s*voucher/.test(label)) facts.storewide = list(lines);
    else if (/spend\s*(and|&)\s*win/.test(label)) readSpendWin(lines, facts, notes);
    else if (/gwp|gift/.test(label)) readGifts(lines, facts, notes);
    else if (lines.length) notes.push(`skipped row "${grid[r][0].trim()}" (unknown label)`);
  }
  return { facts, notes };
}

/** The Shopee part of a cell, without host notes, list markers or empty values. */
function shopeeLines(text) {
  let current = 'all';
  const out = [];
  for (let line of String(text).replace(/[⁠​]/g, '').split(/\r?\n/)) {
    line = line.trim();
    const label = line.match(/^(shopee|tiktok|lazada)\s*:\s*(.*)$/i);
    if (label) { current = label[1].toLowerCase(); line = label[2].trim(); }
    if (current !== 'all' && current !== PLATFORM) continue;
    line = line.replace(/^(\d+[.)]|[-•–*·])\s*/, '').trim();
    if (!line || /^(n\/?a|-|yes|no)$/i.test(line)) continue;
    if (/^(\*|note\b)/i.test(line) || /\bprice\b/i.test(line)) continue;            // host notes, price tiers
    if (line.length > 15 && line === line.toUpperCase() && /[A-Z]{4}/.test(line)) continue; // ALL-CAPS warnings
    if (/^\d{1,2}\s+[a-z]{3,9}$/i.test(line)) continue;                               // bare dates ("1 Sep")
    out.push(line);
  }
  return out;
}

function list(lines) {
  return lines.filter((l) => !/:$/.test(l)).map(tidyVoucher).join(', ');
}

/** "$2 OFF no minimum spend" -> "$2 off no min spend"; "7% off $30, cap $3" -> "7% off min spend $30 (capped $3)". */
function tidyVoucher(s) {
  s = s.replace(/\bOFF\b/g, 'off').replace(/minimum/gi, 'min').replace(/\s+/g, ' ');
  s = s.replace(/off\s+(\$\d+)\s*,\s*cap\s+(\$\d+)/i, 'off min spend $1 (capped $2)');
  s = s.replace(/^(\$\d+)\s+off\s+with\s+(\$\d+)\s+spend$/i, '$1 off min spend $2');
  s = s.replace(/^min\.?\s*spend\s+(\$\d+),?\s*get\s+(\d+%)\s+off\s*\(cap\s+(\$\d+)\)$/i, '$2 off min spend $1 (capped $3)');
  return s.trim();
}

/** "Product / 2x per livestream / Spend minimum $38 & comment order ID" -> $38 and the product. */
function readSpendWin(lines, facts, notes) {
  if (!lines.length) return;
  const text = lines.join(' ');
  const spend = text.match(/spend\s*(min(imum)?\.?\s*)?(\$\s?[\d,.]+)/i);
  const prize = lines.find((l) => !/spend|per\s+live|comment|participate/i.test(l));
  if (spend && prize) {
    facts.winspend = spend[3].replace(/\s/g, '');
    facts.winprize = prize.replace(/^sebamed\s+/i, '').replace(/\s*\((\d+\s*ml)\)/i, ' $1');
  } else notes.push(`couldn't read Spend & Win "${text}"`);
}

/** GWP tiers -> lowest tier as the free gift, the rest as gift tiers (new items only). */
function readGifts(lines, facts, notes) {
  const tiers = new Map();
  let last = null;
  for (const line of lines) {
    if (/^worth\s/i.test(line) && last) { last.worth = last.worth || line.match(/\$[\d.]+/)[0]; continue; }
    const spend = line.match(/min(imum)?\.?\s*spend\s*(of\s*)?(\$\s?\d+)/i);
    const any = /no min(imum)? spend|any purchase/i.test(line);
    if (!spend && !any) continue;                       // headings like "Livestream GWP:"
    const amount = any ? 0 : Number(spend[3].replace(/[$\s]/g, ''));
    // The gift is what follows "FREE", else what follows the spend amount.
    const free = line.match(/\bfree\b\s*(.*)$/i);
    const after = free ? free[1] : line.slice(line.search(/\$\s?\d/)).replace(/^\$\s?\d+\s*[:,-]?\s*/, '');
    const worth = (line.match(/worth\s*(\$[\d.]+)/i) || [])[1];
    const items = after.replace(/[,(]?\s*worth\s*\$[\d.]+\s*\)?/i, '').replace(/[,.]\s*$/, '').trim()
      .split(/\s+\+\s+/).map((s) => s.replace(/^free\s+/i, '').replace(/^sebamed\s+/i, '').trim()).filter(Boolean);
    if (!tiers.has(amount)) tiers.set(amount, (last = { amount, items, worth }));
  }
  const sorted = [...tiers.values()].sort((a, b) => a.amount - b.amount);
  if (!sorted.length) { if (lines.length) notes.push(`couldn't read GWP "${lines.join(' / ')}"`); return; }
  const first = sorted[0];
  facts.gift = `${first.items.join(' + ')}${first.worth ? ` (worth ${first.worth})` : ''} with ${first.amount ? `min spend $${first.amount}` : 'any purchase'}`;
  let have = first.items;
  const rest = sorted.slice(1).map((t, i, arr) => {
    const extra = t.items.filter((x) => !have.some((h) => norm(h) === norm(x)));
    have = t.items;
    const isLast = i === arr.length - 1;
    return `Spend $${t.amount}: + ${(extra.length ? extra : t.items).join(' + ')}${isLast && t.worth ? ` (worth ${t.worth} in total)` : ''}`;
  });
  facts.gifttiers = rest.join('. ');
}

// ---- Writing the sales sheet -----------------------------------------------

function writeSales(sheet, result) {
  const data = sheet.getDataRange().getValues();
  const header = data[0].map((h) => String(h).trim().toLowerCase());
  const col = (re) => header.findIndex((h) => re.test(h));
  const C = {
    name: col(/sale name|^sale$/), start: col(/start/), end: col(/^end/), voucher: col(/live voucher/),
    winspend: col(/win.*(min|spend)/), winprize: col(/win.*prize/), gift: col(/free gift/), gifttiers: col(/gift tier/),
    storewide: col(/storewide/), check: col(/^check$/), auto: col(new RegExp('^' + AUTO_HEADER.toLowerCase() + '$')),
  };
  if (C.auto < 0) { C.auto = header.length; sheet.getRange(1, C.auto + 1).setValue(AUTO_HEADER).setFontWeight('bold'); }
  const tz = Session.getScriptTimeZone();
  const stamp = Utilities.formatDate(new Date(), tz, 'd MMM HH:mm');
  const mark = (notes) => `${AUTO_MARK} · ${stamp}` + (notes.length ? ` · ⚠ ${notes.join('; ')}` : '');
  const setFacts = (row, facts) => {
    for (const k of ['voucher', 'winspend', 'winprize', 'gift', 'gifttiers', 'storewide'])
      if (C[k] >= 0) sheet.getRange(row + 1, C[k] + 1).setValue(facts[k]);
  };
  let rows = data.length;

  // Everyday row: the one without dates.
  if (result.everyday) {
    const r = data.findIndex((row, i) => i > 0 && !String(row[C.start]).trim() && !String(row[C.end]).trim());
    if (r > 0) { setFacts(r, result.everyday.facts); sheet.getRange(r + 1, C.auto + 1).setValue(mark(result.everyday.notes)); }
  }
  // Sale rows, matched by their dates as written ("2026-12-11 20:00"), so the
  // sheet's and the script's time zones can't make the same dates look different.
  // EXAMPLE rows are never touched.
  const sheetTz = sheet.getParent().getSpreadsheetTimeZone();
  const extra = [];   // older copies of the same campaign added by this script
  for (const s of result.sales) {
    const start = dateKey(s.start, tz), end = dateKey(s.end, tz);
    const matches = [];
    for (let i = 1; i < data.length; i++)
      if (dateKey(data[i][C.start], sheetTz) === start && dateKey(data[i][C.end], sheetTz) === end
        && !/^example/i.test(String(data[i][C.name]))) matches.push(i);
    const r = matches.length ? matches[0] : rows++;
    // Keep the first row for these dates; remove copies that this script added.
    matches.slice(1).filter((i) => String(data[i][C.auto]).startsWith(AUTO_MARK)).forEach((i) => extra.push(i));
    sheet.getRange(r + 1, C.name + 1).setValue(s.name);
    sheet.getRange(r + 1, C.start + 1).setValue(Utilities.formatDate(s.start, tz, 'yyyy-MM-dd HH:mm'));
    sheet.getRange(r + 1, C.end + 1).setValue(Utilities.formatDate(s.end, tz, 'yyyy-MM-dd HH:mm'));
    setFacts(r, s.facts);
    sheet.getRange(r + 1, C.auto + 1).setValue(mark(s.notes));
    if (C.check >= 0 && r >= 2 && !sheet.getRange(r + 1, C.check + 1).getFormula())
      sheet.getRange(r, C.check + 1).copyTo(sheet.getRange(r + 1, C.check + 1));
  }
  extra.sort((a, b) => b - a).forEach((i) => sheet.deleteRow(i + 1));   // bottom-up, so row numbers stay right
  sheet.getRange(1, C.auto + 1).setNote(result.notes.length ? `${stamp}: ${result.notes.join('; ')}` : '');
}

// ---- Helpers (no Google services: also tested outside Apps Script) ----------

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];

/** "1st to 11th Dec 7:59pm", "11 Dec 8pm to 17th Dec 11:59pm", "14th 8pm - 15th" -> {start, end}. */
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
  if (a.month < 0) a.month = b.month = now.getMonth();   // "14th 8pm - 15th": this month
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

/** "double digit" + 11-17 Dec -> "12.12 Sale"; "Payday" -> "Payday Sale"; "Mid-Month" -> "Mid-Month Sale". */
function saleName(kind, start, end) {
  if (/payday/i.test(kind)) return 'Payday Sale';
  if (/mid[\s-]*month/i.test(kind)) return 'Mid-Month Sale';
  for (let d = new Date(start.getFullYear(), start.getMonth(), start.getDate()); d <= end; d.setDate(d.getDate() + 1))
    if (d.getDate() === d.getMonth() + 1) return `${d.getMonth() + 1}.${d.getMonth() + 1} Sale`;
  return kind.replace(/\b\w/g, (x) => x.toUpperCase()) + ' Sale';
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
