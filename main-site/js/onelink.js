// The OneLink GFTV chapter (index.html, #onelink): GFTV's free link-in-bio
// page at links.gftv.asia.
//
// - The name field is a plain form to OneLink's sign-up, which reads ?slug=
//   as the name to claim. Here the name is tidied as it is typed, by
//   OneLink's own rule (js/slug-check.js on links.gftv.asia): lower case,
//   spaces to dashes, nothing but a-z, 0-9 and dashes. An empty name goes to
//   the sign-up page without one.
// - The sample phone shows the name being typed: in its address, as the
//   page's name, and as the page's QR code, drawn with the same encoder and
//   colours as the share dialog (js/share.js).
// - While the field is empty and nobody is in it, the phone's address types
//   out the GFTV team's own page names in turn, so the chapter is never
//   quite still. Not with reduced motion.
// - The chapter's sample links and perks rise into place once it comes into
//   view (.onelink-in in style.css). Without scripts, nothing is hidden.

import { t, onChange } from '../assets/i18n/i18n.js';

// Example names: the GFTV team's own OneLink pages, the same in every
// language.
const EXAMPLES = [
  'augy', 'bunbundmn', 'darkblizz', 'hoar', 'jibby', 'kaih',
  'kat', 'patihjantung', 'pawsry', 'sylveonzav25', 'thebrunofoxy',
];
const TYPE_MS = 90;
const HOLD_MS = 1800;
const QR_CELL = 4;

export function normaliseSlug(value) {
  return String(value || '').trim().toLowerCase().replace(/\s+/g, '-').replace(/[^a-z0-9-]/g, '');
}

function token(name) {
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

export function initOneLink() {
  const chapter = document.getElementById('onelink');
  const form = document.getElementById('onelinkClaim');
  const input = document.getElementById('onelinkSlug');
  const mockSlug = document.getElementById('onelinkMockSlug');
  const mockName = document.getElementById('onelinkMockName');
  const qrBox = document.getElementById('onelinkMockQr');
  if (!chapter || !form || !input || !mockSlug || !mockName) return;

  const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)')?.matches;

  // The QR code of the address on the phone, redrawn when it changes.
  let qrModule = null;
  let qrFor = null;
  const canvas = document.createElement('canvas');
  qrBox?.appendChild(canvas);
  async function drawQr(slug) {
    if (!qrBox || qrFor === slug) return;
    qrFor = slug;
    try {
      if (!qrModule) qrModule = (await import('./vendor/qrcode.module.js')).default;
    } catch {
      qrBox.hidden = true;
      return;
    }
    if (qrFor !== slug) return;
    const code = qrModule(0, 'M');
    code.addData(`https://links.gftv.asia/${slug}`);
    code.make();
    const count = code.getModuleCount();
    const size = (count + 2) * QR_CELL;
    canvas.width = size;
    canvas.height = size;
    const context = canvas.getContext('2d');
    context.fillStyle = token('--qr-bg') || '#ffffff';
    context.fillRect(0, 0, size, size);
    context.fillStyle = token('--qr-fg') || '#000000';
    for (let row = 0; row < count; row += 1) {
      for (let column = 0; column < count; column += 1) {
        if (code.isDark(row, column)) context.fillRect((column + 1) * QR_CELL, (row + 1) * QR_CELL, QR_CELL, QR_CELL);
      }
    }
  }

  // The field's example name, in the page's language. Set here rather than
  // with data-i18n-attr, because it must be a name the field accepts: the
  // languages written by scripts in tools/ (Braille, Morse code, Ogham,
  // syllabics and so on) turn it into their own letters, so any example that
  // is not plain a-z, 0-9 and dashes falls back to "yourname".
  function setPlaceholder() {
    const example = t('onelink.claim-placeholder');
    input.placeholder = /^[a-z0-9-]+$/.test(example) ? example : 'yourname';
  }

  // What the phone shows: the typed name, or an example, or the placeholder.
  // The examples show exactly what is typed, so between two of them the
  // phone is blank for a moment rather than flashing "Your name"; the
  // no-break space keeps the name's line, so nothing below it jumps.
  function show(slug, { qr = true, demo = false } = {}) {
    setPlaceholder();
    mockSlug.textContent = slug || (demo ? '' : input.placeholder || 'yourname');
    mockName.textContent = slug || (demo ? '\u00a0' : t('onelink.mock.name'));
    if (qr) drawQr(slug || input.placeholder || 'yourname');
  }
  function bump() {
    mockSlug.classList.remove('bump');
    // Restart the little pop on every change.
    void mockSlug.offsetWidth;
    mockSlug.classList.add('bump');
  }

  input.addEventListener('input', () => {
    const tidy = normaliseSlug(input.value).slice(0, 32);
    if (tidy !== input.value) input.value = tidy;
    stopDemo();
    show(tidy);
    bump();
  });
  input.addEventListener('focus', stopDemo);
  input.addEventListener('blur', () => { if (!input.value) startDemo(); });

  form.addEventListener('submit', () => {
    const tidy = normaliseSlug(input.value).replace(/^-+|-+$/g, '');
    input.value = tidy;
    // No name: the sign-up page itself, without an empty ?slug=.
    if (!tidy) input.removeAttribute('name');
    else input.setAttribute('name', 'slug');
    if (typeof window.gtag === 'function') window.gtag('event', 'onelink_claim', { has_name: Boolean(tidy) });
  });

  // The example names, typed and deleted in turn on the phone's address.
  let demoTimer = 0;
  let demoOn = false;
  let inView = false;
  function stopDemo() {
    demoOn = false;
    clearTimeout(demoTimer);
  }
  function startDemo() {
    if (reduce || demoOn || input.value || document.activeElement === input || !inView) return;
    demoOn = true;
    let which = 0;
    let length = 0;
    let typing = true;
    const step = () => {
      if (!demoOn) return;
      const word = EXAMPLES[which];
      if (typing) {
        length += 1;
        show(word.slice(0, length), { qr: length === word.length, demo: true });
        if (length === word.length) {
          typing = false;
          demoTimer = setTimeout(step, HOLD_MS);
          return;
        }
      } else {
        length -= 1;
        show(word.slice(0, length), { qr: false, demo: true });
        if (length === 0) {
          typing = true;
          which = (which + 1) % EXAMPLES.length;
        }
      }
      demoTimer = setTimeout(step, typing ? TYPE_MS : TYPE_MS / 2);
    };
    length = 0;
    step();
  }

  // Into view: the reveal once, and the examples only while it is on screen.
  chapter.classList.add('onelink-ready');
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((entries) => {
      for (const entry of entries) {
        inView = entry.isIntersecting;
        if (inView) {
          chapter.classList.add('onelink-in');
          startDemo();
        } else {
          stopDemo();
          if (!input.value) show('');
        }
      }
    }, { threshold: 0.15 }).observe(chapter);
  } else {
    chapter.classList.add('onelink-in');
  }

  // A new language: the placeholder and the page name follow it.
  onChange(() => {
    if (!demoOn) show(normaliseSlug(input.value));
  });
  // A new colour theme or mode does not change the QR code: it is dark on
  // light in every theme (--qr-bg, --qr-fg).
  show('');
}
