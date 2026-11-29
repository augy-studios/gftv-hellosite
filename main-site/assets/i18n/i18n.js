// assets/i18n/i18n.js
// The runtime from i18n-retrofit-spec.md section 15, as written.
let locales = {};
let registry = [];
let active = 'en';
let fallback = 'en';
let storageKey = 'locale';
let debug = false;
const listeners = new Set();

function warn(...args) { if (debug) console.warn('[i18n]', ...args); }

function readStored() {
  try { return localStorage.getItem(storageKey); } catch { return null; }
}
function writeStored(code) {
  try { localStorage.setItem(storageKey, code); } catch { /* not remembered */ }
}

function known(code) {
  return registry.find(l => l.code.toLowerCase() === String(code).toLowerCase());
}

// A tag's script, filled in by Intl where the tag leaves it out (zh-TW is
// Traditional Chinese, Hant; zh-SG Simplified, Hans), and its region only if
// the tag names one: Intl would make a bare "en" en-US, and a device that
// just says English should get the site's first English, en-GB.
function subtags(tag) {
  try {
    const loc = new Intl.Locale(tag);
    return { script: loc.maximize().script || '', region: loc.region || '' };
  } catch {
    return { script: '', region: '' };
  }
}

// The site language closest to a device tag among those sharing its base
// language: same script first, then same region, then registry order. So with
// zh-SG and zh-HK on the site, zh-TW gets zh-HK (both Traditional); with only
// zh-SG, it gets zh-SG. (English is settled before this, by english().)
function closest(tag, lang, list) {
  const siblings = list.filter(l => l.code.split('-')[0].toLowerCase() === lang);
  if (siblings.length <= 1) return siblings[0];
  const want = subtags(tag);
  const score = (l) => {
    const have = subtags(l.code);
    return (want.script && have.script === want.script ? 2 : 0)
      + (want.region && have.region === want.region ? 1 : 0);
  };
  return siblings.reduce((best, l) => (score(l) > score(best) ? l : best));
}

// Device base languages the site has under another code. Plain Norwegian (no,
// no-NO) is written Bokmål by most readers, and browsers treat it as nb, so it
// gets nb rather than falling through to English; Nynorsk stays nn. Filipino
// (fil, fil-PH) is the standard form of Tagalog, which the site has as tl.
const ALIASES = { no: 'nb', fil: 'tl' };

// Languages whose main variant is in their own script but whose readers mostly
// read Latin letters day to day: a device asking for the language without
// naming a script (su, su-ID, cia) gets the Latin variant. The script variant
// stays first in the language dialog, and a device that names it (su-Sund)
// still gets it.
const LATIN_FIRST = { su: 'su-Latn', cia: 'cia-Latn' };

function latinFirst(tag, lang, find) {
  const latin = LATIN_FIRST[lang];
  if (!latin || String(tag).split('-').slice(1).some((s) => /^[a-z]{4}$/i.test(s))) return undefined;
  return find(latin);
}

function deviceTags() {
  const tags = navigator.languages && navigator.languages.length
    ? navigator.languages
    : [navigator.language];
  return tags.filter(Boolean).map((tag) => {
    const [lang, ...rest] = String(tag).split('-');
    const alias = ALIASES[lang.toLowerCase()];
    return alias ? [alias, ...rest].join('-') : tag;
  });
}

// The device's languages, in its order of preference, each tried against
// `list` as: the exact code (pt-BR), its base language (pt), then the closest
// entry sharing that base (pt-PT finds pt-BR). The last step goes beyond
// section 5 of the spec: without it, a device set to en-US then fr would skip
// the site's en-GB and land on French.
//
// English is settled first, by one rule: a device in American English (en-US,
// or any tag with the region US) gets en-US, and every other English (plain
// en, en-AU, en-SG, en-IN ...) gets British English, en-GB. The other English
// variants (Singlish, Pirate, uwu, Braille, Morse code) are only ever picked
// by the reader, never matched to a device.
function english(tag, find) {
  if (tag.split('-')[0].toLowerCase() !== 'en') return undefined;
  const gb = find('en-GB');
  if (!gb) return undefined;
  return (subtags(tag).region === 'US' && find('en-US')) || gb;
}

function matchDevice(list) {
  const find = (code) => list.find(l => l.code.toLowerCase() === String(code).toLowerCase());
  for (const tag of deviceTags()) {
    const en = english(tag, find);
    if (en) return en;
    const lang = tag.split('-')[0].toLowerCase();
    const latin = latinFirst(tag, lang, find);
    if (latin) return latin;
    const exact = find(tag);
    if (exact) return exact;
    const base = find(lang);
    if (base) return base;
    const sibling = closest(tag, lang, list);
    if (sibling) return sibling;
  }
  return undefined;
}

// A stored choice wins, then the device's languages, then the default.
function detect() {
  const stored = readStored();
  if (stored && known(stored)) return known(stored).code;
  const match = matchDevice(registry);
  return match ? match.code : fallback;
}

// Of the given codes, the one the device's languages come closest to, or
// undefined. The switcher uses it to pick which variant of a language a row
// stands for before the reader opens its dropdown.
export function deviceChoice(codes) {
  const list = registry.filter(l => codes.includes(l.code));
  const match = matchDevice(list);
  return match ? match.code : undefined;
}

function interpolate(str, params) {
  return str.replace(/\{(\w+)\}/g, (m, name) => {
    if (params && name in params) return String(params[name]);
    warn('unmatched placeholder', name, 'in', str);
    return m;
  });
}

function lookup(key, code) {
  const table = locales[code];
  return table && Object.prototype.hasOwnProperty.call(table, key) ? table[key] : undefined;
}

// en-ARR (Pirate) is not a tag Intl accepts, so its plural rules are those of
// its base language, en.
function pluralRules(code) {
  try { return new Intl.PluralRules(code); } catch { return new Intl.PluralRules(code.split('-')[0]); }
}

export function t(key, params) {
  let k = key;
  if (params && typeof params.count === 'number') {
    const cat = pluralRules(active).select(params.count);
    if (lookup(`${key}.${cat}`, active) !== undefined) k = `${key}.${cat}`;
    else if (lookup(`${key}.other`, active) !== undefined) k = `${key}.other`;
  }
  let str = lookup(k, active);
  if (str === undefined) {
    warn('missing key', k, 'in', active);
    str = lookup(k, fallback);
  }
  if (str === undefined) {
    warn('missing key', k, 'in fallback', fallback);
    return key;
  }
  return interpolate(str, params);
}

export function applyTo(root = document) {
  const params = el => {
    const raw = el.getAttribute('data-i18n-params');
    if (!raw) return undefined;
    try { return JSON.parse(raw); } catch { warn('bad data-i18n-params on', el); return undefined; }
  };
  root.querySelectorAll('[data-i18n]').forEach(el => {
    el.textContent = t(el.getAttribute('data-i18n'), params(el));
  });
  root.querySelectorAll('[data-i18n-attr]').forEach(el => {
    el.getAttribute('data-i18n-attr').split(',').forEach(pair => {
      const [attr, key] = pair.split(':').map(s => s.trim());
      if (attr && key) el.setAttribute(attr, t(key, params(el)));
    });
  });
}

function applyDocument() {
  const entry = known(active);
  document.documentElement.lang = active;
  document.documentElement.dir = entry && entry.dir ? entry.dir : 'ltr';
  applyTo(document);
}

export function setLocale(code) {
  const entry = known(code);
  if (!entry || entry.code === active) return;
  active = entry.code;
  writeStored(active);
  applyDocument();
  listeners.forEach(fn => fn(active));
}

export function getLocale() { return active; }
export function getLocales() { return registry.slice(); }
export function onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); }

export function init(opts) {
  locales = opts.locales;
  registry = opts.registry;
  fallback = opts.defaultLocale || 'en';
  storageKey = opts.storageKey || 'locale';
  debug = opts.debug ?? ['localhost', '127.0.0.1'].includes(location.hostname);
  active = detect();
  applyDocument();
  return active;
}
