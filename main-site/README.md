# main-site

The GFTV HelloSpot website, served at hello.globalfurry.tv. It is static HTML,
CSS and ES modules with no build step. Three.js is vendored in
`js/vendor/three.module.min.js` (r169, MIT, licence beside it), and the QR
encoder in `js/vendor/qrcode.module.js` (qrcode-generator 2.0.4, MIT, licence
beside it), so the site loads nothing from a third-party host except Google
Analytics.

## The page

`index.html` is one scrolling story in seven chapters:

1. **The name card.** The card, drawn in 3D exactly over the picture in the
   page, with its smile drawn separately on top. The hero is pinned: as you
   scroll, the page holds still while the card turns over to its back and the
   smile drops off it to below the card. Once the card has turned and the page
   moves on, the line grows out of the smile's mouth. Its head stays a little
   below the middle of the screen, so it grows as you scroll, and it finishes
   the closing smile as you reach the bottom of the page.
2. **How a HelloSpot works.** Three short steps.
3. **Friends made at HelloSpots.** The photo ring. Every photo in `photos.json`
   stands on a ring that turns as you scroll, with a caption for the photo at
   the front.
4. **Takagi when?** A ramen bowl in the middle of the screen. It tips towards
   you and gets eaten, while the caption goes from "Takagi when?" to "Takagi
   now." to "Takagi eaten."
5. **Wait, what is GFTV?** From the About page on the GFTV blog.
6. **Get your own OneLink for free!** An advert for OneLink GFTV
   (links.gftv.asia), GFTV's own link-in-bio page, for readers who have no
   links page yet, or who do not want to pay for features elsewhere: it is
   free, with no paid tiers. The words and a "Choose your page name" field on
   one side; on the other, a sample phone showing a OneLink page among flat
   shapes in the four GFTV colours; six perks below. The field is a plain
   form to `https://links.gftv.asia/register?slug=name`, which OneLink reads
   as the name to claim, so it works without scripts; `vercel.json` lets the
   form go there (`form-action`). `js/onelink.js` tidies the name as it is
   typed, by OneLink's own rule (lower case, spaces to dashes, only a-z, 0-9
   and dashes), and shows it live on the phone: in its address, as the page
   name and as the page's QR code. While the field is empty, the phone's
   address types out the GFTV team's own page names in turn, and the sample
   links and perks rise into place as the chapter comes into view; with reduced motion
   neither happens. The phone and its shapes are hidden from assistive
   technology, as everything they say is in the words beside them. It names
   no other link-in-bio service.
7. **See you at the next HelloSpot!** The line comes home as the smile. Once
   the smile is whole it fades from the soft tint back to full strength, and
   the HelloSmile sticker (`assets/HelloSmile-V2.png`) fades in over it, its
   own smile exactly on the drawn one. Then the line's tail catches up with it,
   running down after the head into the smile, so no line is left trailing
   out of the sticker. Scrolling back up brings the line back.

The smile line runs through the whole page, from the card's smile to the
closing one. It weaves left and right, in and out of the screen, and draws
itself as you scroll.

Behind it all, faint shapes like those in GFTV's 12th anniversary artwork
(circles, semicircles, quarter circles and squares), in the four GFTV colours
only (the wordmark's red, yellow, green and blue), are scattered at the sides of the screen at different depths. Near ones slide
past faster than far ones as you scroll, and each one turns slowly and floats
on its own, like particles, so the background is never quite still. On phones
only their edges peek in. With the scene off they are flat pictures fixed to
the page, still turning slowly, and the 404 page has a few too. With reduced
motion nothing moves.

The line is wet paint: moving the mouse (or a finger) across it smudges it,
dragging it along before it springs back. Scrolling alone never smudges it.
Written for this site, inspired by lusion.co.

The browser's scroll bar is hidden. In its place, down the right edge, is one
dot per chapter: passed chapters are ticked, the current one is ringed, the
track between them fills as you scroll, and each dot is a link to its chapter
that shows the chapter's name on hover or focus.

Down the top left of the page, from just below the header, float GFTV's
socials and links, each icon a glass circle of its own (with no bar behind them). The icons are faint until one of them is
hovered or has keyboard focus; then the whole column comes up to full
strength. Touch screens, which cannot hover, show them stronger at rest (the top right in a right-to-left language, as
the section dots move to the left there). The social platforms come first,
ordered by how widely each platform is used in Asia, where GFTV's audience is
(YouTube, Facebook, Instagram, the three Telegram channels, Bilibili, X,
Spotify, LinkedIn, Bluesky, Patreon, Ko-fi, Barq!), then a rule, then GFTV's own links (the two Join forms,
Careers@GFTV, PolicySpot, HelloEvents, FURST). Each link keeps GFTV's short
address (`gftv.asia/...`, `yt.globalfurry.tv` and so on) where it has one. A
link's name shows beside it on hover or focus. When the column is taller than
the room below the header, it is cut off at the bottom of the screen and moves
with the page instead of scrolling by itself: its first icon at the top of the
page, its last at the bottom (`js/gftv-links.js`). The icons are one colour,
the theme's text colour, like every other icon on the site: the theme allows
no brand colours. Its names are brand and site names, the same in every
language, and are written in `index.html`; only the Join links and the
column's name for screen readers have words, which are in the language files
(`links.*`).

The site opens in the **Hello** colour theme (yellow), in light mode. Readers
can switch to Classic, dark or time-based in the theme dialog.

### Pictures

Every picture on the page (the card, the gallery and ramen photos, the closing
smile) is the original file, fetched by `js/blob-images.js` and shown through a
`blob:` URL. In the markup a picture has `data-src` rather than `src`. Opening
one in a new tab, or copying its address, gives a `blob:` URL. The 3D scene
uses the same cache, so each file is downloaded once.

Chapters 1, 3 and 4 are pinned: the chapter is tall, its stage is
`position: sticky`, and scrolling through it drives the card, the ring and the
bowl.

### Without the 3D scene

`js/scene-flag.js` runs in `<head>` and sets `scene-on` or `scene-off` on
`<html>` before first paint. The scene is off for anyone who asks their device
for reduced motion, and in browsers without WebGL. The page then shows the
same content as an ordinary page: the card picture, a photo grid, all three
Takagi lines with the ramen photos, and the flat HelloSmile at the end. If the
scene fails after starting (it cannot load, or WebGL is lost), the page
switches to that layout.

## Files

| Path | What it is |
| --- | --- |
| `index.html`, `404.html` | The two pages. |
| `style.css` | Section 1 is the GFTV theme contract (`../docs/gftv-theme.md`), shared with the sister sites. Section 2 is the site chrome, section 3 the story. |
| `photos.json` | The gallery, in order. Written by `../tools/photos.py`, safe to edit by hand. |
| `assets/` | Every picture the page shows (the card's two faces, gallery and ramen photos), and the Proxima Nova font. |
| `images/` | The flat HelloSmile (made by `../tools/make-icons.py`) and the manifest screenshots. |
| `js/shapes-data.js` | The background shapes: where each one is, its kind, colour, size and depth. `js/scene/shapes.js` draws them in 3D, `js/backdrop-static.js` as still pictures. |
| `js/section-dots.js` | The dots that stand in for the scroll bar. |
| `js/onelink.js` | The OneLink GFTV chapter: tidies the name in its field, shows it on the sample phone with its QR code, types the GFTV team's page names while the field is empty, and reveals the chapter as it comes into view. |
| `js/gftv-links.js` | The column of GFTV's socials and links down the top left: keeps it below the header and moves it with the page when it does not fit. Its links are in `index.html`, ordered and explained in the comment above them. |
| `js/liquid-glass.js` | Moves the shine on the content cards' edges with the scroll. |
| `js/glass.js`, `js/glass-page.js`, `js/glass-blobs.js`, `liquid-glass.css` | Liquid glass, see below. |
| `js/scene/paint.js` | The smudge on the line. |
| `js/blob-images.js` | Shows pictures through `blob:` URLs, for the page and the 3D scene. |
| `assets/i18n/` | The words of the site in each language, and the code that swaps them. See Languages below. |
| `js/icons.js` | The site's icons: the line icons, and the one-colour brand marks of the GFTV links column (Simple Icons, CC0, and Barq!'s from barq.app). |
| `js/chrome.js` | What every page shares: theme, icons, pictures, dialogs, the update bar, the sticky header, the share dialog. |
| `js/share.js` | The "Share the page" button in the footer and its dialog: a QR code for hello.globalfurry.tv with the app icon (`HSP-512.png`) in the middle, to download, copy or share. Drawn like the GFTV Redirects Portal's QR codes: high error correction so the icon can cover the middle, dark on light in every theme (`--qr-bg`, `--qr-fg` in section 1 of `style.css`). It always encodes the live site's address, whichever address the page was opened at. |
| `js/app.js` | The home page: the chrome, the photo list, and starting the scene. |
| `js/scene/` | The 3D scene. `main.js` explains how scene units map to page pixels; there is one module per part (card, smile, smile line, photo ring, bowl). `card.js` holds the hero's timeline. |
| `js/scene/smile-shape.js` | The card's smile, measured from the artwork. Re-measure it if the card's front changes; the comment says how. |
| `js/prepaint.js`, `js/theme.js` | The theme's two axes (colour theme and light, dark or time-based mode), from `../docs/gftv-theme.md`. |
| `js/official-bar.js` | The official GFTV site banner, from `../docs/gftv-official.md`. |
| `js/update-bar.js`, `sw.js` | The service worker and the "new version is ready" bar, from `../docs/update-bar-spec.md`. |

## Rules worth knowing

- **Raise `VERSION` in `sw.js` by one** (it is a whole number) whenever
  anything in its `PRECACHE` list changes. That covers every page, stylesheet
  and script, the card faces and the icons. `photos.json` and the gallery photos are not precached, so adding
  a photo needs no bump.
- **No inline scripts or styles.** The Content-Security-Policy in `vercel.json`
  refuses them. Put scripts in files and set styles with `element.style` or
  classes.
- **No gradients, with one logged exception.** The theme forbids gradients.
  HelloSpot's content cards (`.liquid` in `style.css`: the three steps and
  "Wait, what is GFTV?") have a slight shine along their edge, a soft gradient
  that moves round the edge with the scroll (`js/liquid-glass.js`). That is
  the only place a gradient is allowed; it was asked for, and stays on the
  edge of `.liquid`.
- **No brand colours, with one logged exception.** The OneLink chapter uses
  the four GFTV colours (the wordmark's red, yellow, green and blue, the same
  as the background shapes) as flat colour: the sample phone's links and the
  shapes round the phone, with dark ink on them, and the perks' icons, each in
  its colour on a glass disc ringed in the same colour (clear glass in dark
  mode, smoked glass in light mode so the yellow stays visible)
  (`--gftv-*` in section 1 of `style.css`). They are the same in every theme.
  It was asked for, to make the advert lively; it is flat colour, never a
  gradient, and stays in that chapter.
- **No hardcoded colours** outside section 1 of `style.css`. The 3D scene reads
  the theme tokens too (`js/scene/colours.js`): the smile and the line are the
  text colour softened towards the page background, so they sit behind the
  words. The only fixed colours are the card's printed ink and the ramen,
  which are objects rather than interface.
- **Every word the reader sees comes from `assets/i18n/en-GB.json`.** A new
  sentence on the page gets a key there (and in every other language file),
  and the element gets `data-i18n="the.key"`, or `t('the.key')` in a script.
  See Languages below.

## Liquid glass

The header (once the page scrolls under it), the GFTV links column, the update
bar and the dialogs are liquid glass, as set out in
`../docs/liquid-glass-spec.md`. Content cards are plain. `js/glass.js` lists
what is glass, `js/glass-page.js`, `js/glass-blobs.js` and `liquid-glass.css` draw it, and the end
of `style.css` fits it to the site. The bend shows in Chromium browsers; others
get frosted glass. The theme dialog has a Graphics setting: Low goes back to
the frosted look.

## Languages

Every word on the site is in a language file, and a button next to the theme
button in the header picks the language. There are 111, listed in
`assets/i18n/locales.js`, with British English as the source and default.
They include English (US), Pirate, uwu, Singlish (`en-SINGLISH`), Braille
and Morse code, Taglish (`tl-TAGLISH`) and Tagalog in Baybayin (`tl-Tglg`) beside Tagalog, Naijá
(Nigerian) Pidgin, Latin, a romanised variant
(`-Latn`) of every language not written in Latin letters (Arabic's is
Arabizi, Hebrew's `he-Latn`, and Persian's Finglish, `fa-Latn`), Palestinian Arabic (`ar-PS`, written as
spoken, with its own Arabizi, `ar-Latn-PS`) beside Modern Standard Arabic, Malay in Jawi (`ms-Arab`) beside Malay in Latin
letters, Cia-Cia in Hangul (`cia`) beside Cia-Cia in Latin letters (`cia-Latn`), Plains Cree in syllabics (`crk`) beside Plains Cree in Latin letters (`crk-Latn`), Cherokee in its syllabary (`chr`) with its romanisation (`chr-Latn`), Sundanese in Aksara Sunda (`su`) beside Sundanese in Latin letters (`su-Latn`), Old Irish in Ogham (`sga`) beside Old Irish in Latin letters (`sga-Latn`), Turkish (`tr`) beside Turkish in Armenian letters as printed before 1928 (`tr-Armn`, Armeno-Turkish), and Rusyn (`rue`, Carpathian) with Pannonian Rusyn (`rue-RS`, Vojvodina) and a romanisation of each (`rue-Latn`, `rue-Latn-RS`). Arabic, Hebrew, Jawi, Persian (`fa`, Farsi) and Dhivehi are written right to left (see
Right-to-left languages below). The language dialog lists them in alphabetical order. The
setup is the one the GFTV sister sites use, from `../docs/i18n-retrofit-spec.md`.

English (Braille), `en-Brai`, is uncontracted Unified English Braille in
Unicode braille cells, and English (Morse code), `en-MORSE`, is International
Morse code with `·` and `−`, letters a space apart and words ` / ` apart.
Neither is translated by hand: `../tools/make-braille-morse.py` writes both
from `en-GB.json`, so run it after changing any English wording
(`python tools/make-braille-morse.py`, from the repository root). They show
as two more variants in the English row.

Cia-Cia, the language of southern Buton in Indonesia, is written in Hangul
(`cia`, 바하사 찌아찌아), as Baubau's schools have taught it since 2009, and in
Latin letters (`cia-Latn`, Bahasa Cia-Cia), which share a row. The Latin is
Cia-Cia's own spelling, so it is named "(Latin)", not "(Romanised)". Only
`cia-Latn.json` is written by hand: `../tools/make-cia-hangul.py` writes
`cia.json` from it, so run it after changing any Cia-Cia wording
(`python tools/make-cia-hangul.py`, from the repository root). It spells
Hangul the way the Cia-Cia textbooks do (k t p c are ㄲ ㄸ ㅃ ㅉ, so Cia-Cia
is 찌아찌아), keeps brand names in Latin letters, and has a short list of
English loanwords (furry, browser) spelled in Hangul by hand. Hangul needs no
font of its own: every device that shows Korean shows it.

Plains Cree (nêhiyawêwin, of the Canadian prairies) is written in syllabics
(`crk`, ᓀᐦᐃᔭᐍᐏᐣ) and in the Standard Roman Orthography, SRO (`crk-Latn`,
Nêhiyawêwin (Latin)), which share a row, named "(Latin)" as Cia-Cia's is. Only
`crk-Latn.json` is written by hand: `../tools/make-cree-syllabics.py` writes
`crk.json` from it, letter for letter, in western syllabics (the w dot after
the syllable, ᐦ for every h, ᕽ for a final hk, ᙮ for a full stop), so run it
after changing any Cree wording (`python tools/make-cree-syllabics.py`).
Write the Cree in lower case: a word with a capital letter, or with a letter
SRO does not have, is kept in Latin letters, which is how brand names and
English loanwords stay as they are.

Six more pairs work the same way: one file by hand, the other written from
it by a script in `../tools/`, which keeps brand names, web addresses and
`{placeholders}` as they are. Run the script after changing the hand-written
file:

| Pair | Written by hand | Written by | How |
| --- | --- | --- | --- |
| Cherokee, ᏣᎳᎩ (`chr`) and Tsalagi (Romanised) (`chr-Latn`) | `chr-Latn.json` | `make-cherokee.py` | A syllable of the romanisation for each character of Sequoyah's syllabary (osiyo is ᎣᏏᏲ). The script reads each word back and stops if it does not match, and lists any lower case word it could not write, so a typo is not left in Latin letters unnoticed. |
| Sundanese, ᮘᮞ ᮞᮥᮔ᮪ᮓ (`su`) and Basa Sunda (Latin) (`su-Latn`) | `su-Latn.json` | `make-sundanese.py` | Standard Aksara Sunda: vowel signs, the pamaéh ᮪ on a silent consonant, ᮀ ᮁ ᮂ for a final ng, r and h, ᮢ ᮣ ᮡ for r, l and y after a consonant. |
| Old Irish, ᚛ᚌᚑᚔᚇᚓᚂᚉ᚜ (`sga`) and Goídelc (Latin) (`sga-Latn`) | `sga-Latn.json` | `make-ogham.py` | Letter for letter, without length marks; words a space mark apart, each run framed by the feather marks ᚛ ᚜. |
| Русиньскый (`rue`) and Rusyn'skŷj (Romanised) (`rue-Latn`); Руски (Войводина) (`rue-RS`) and Ruski (Romanised) (`rue-Latn-RS`) | `rue.json`, `rue-RS.json` | `make-rusyn-latin.py` | Carpathian Rusyn in the Prešov standard, and Pannonian Rusyn, the separate standard of Vojvodina, as a regional variant in the same row. Both romanised letter for letter with Slovak-style letters (č š ž, ch for х, ŷ for ы, ' for ь; Pannonian и is i). The script stops on a word that mixes Cyrillic and Latin letters. |
| Türkçe (`tr`) and Armeno-Turkish, Թիւրքչէ (Հայատառ) (`tr-Armn`) | `tr.json` | `make-armeno-turkish.py` | The Armenian alphabet with its Western Armenian values, as Armenian presses printed Turkish before 1928 (b պ, d տ, k ք, ç չ, ı ը, ö էօ, ü իւ; Efkâr is Էֆքեար). |
| Tagalog (`tl`) and Tagalog in Baybayin, ᜆᜄᜎᜓᜄ᜔ (ᜊᜌ᜔ᜊᜌᜒᜈ᜔) (`tl-Tglg`) | `tl.json` | `make-baybayin.py` | The modern spelling, which writes every sound: a kudlit above for e or i and below for o or u, the krus-kudlit ᜔ on a consonant with no vowel, ᜍ for r, ᜵ for a comma and ᜶ for a full stop. English loanwords are respelled first as Filipinos say them (website is websayt), from a list in the script, which stops on a word with a letter Baybayin does not have. |

**Wording that still needs a native speaker.** The Cherokee (`chr-Latn.json`),
Cia-Cia (`cia-Latn.json`) and Old Irish (`sga-Latn.json`) wording is a best
attempt that no speaker has checked yet, Cherokee least sure of all; Plains
Cree (`crk-Latn.json`), Sundanese (`su-Latn.json`) and Carpathian Rusyn (`rue.json`) are
closer but worth a read too; Pannonian Rusyn (`rue-RS.json`) needs it more. The scripts these files are turned into follow fixed rules, so a
reviewer only edits the hand-written file and runs its tool again. For
Baybayin (`tl-Tglg`), it is the list of respelled loanwords (`RESPELL` in
`make-baybayin.py`) that wants a Filipino reader. Take a
language off this list once someone who speaks it has been through it.

The OneLink chapter's wording (`onelink.*`, `dots.onelink`) was translated
into every language in one pass and has not been read by speakers yet. Least
sure, beyond the languages above: Manx (`gv`), Dzongkha (`dz`), Lao (`lo`),
Burmese (`my`), Tetun (`tet`), both Rusyns and Malay in Jawi (`ms-Arab`).

`onelink.claim-placeholder` is the example name in the OneLink field, which
only takes a-z, 0-9 and dashes, so it is a plain word in every hand-written
file (`namaanda`, `mingzi`). The languages written by the scripts in
`../tools/` turn it into their own letters; `js/onelink.js` then shows
`yourname` instead.

### The files

| File | What it is | Edit it when |
| --- | --- | --- |
| `assets/i18n/en-GB.json` | Every word on the site in English, one key each: `"hero.title": "You found a HelloSpot!"`. The source every other language copies. | You change wording, or add a sentence. |
| `assets/i18n/<code>.json` | The same keys in another language (`ms.json`, `zh-SG.json` and so on). | You add or update a language. |
| `assets/i18n/locales.js` | The list of languages: which files to load, each language's own name and its writing direction. | You add a language (three lines). |
| `js/text-dir.js` | Sets right-to-left before first paint for a reader who picked Arabic, Hebrew, Jawi, Persian or Dhivehi, or whose device's first language is one of them. Lists the right-to-left codes. | You add a right-to-left language. |
| `sw.js` | The service worker. Its `PRECACHE` list must include every language file, and `VERSION` goes up by one on every change. | You add a language or change any wording. |
| `index.html`, `404.html` | The pages. Each element with words has `data-i18n="key"` (or `data-i18n-attr="alt:key"` for an attribute), with the English still in place as a fallback. | You add a new element with words. |
| `assets/i18n/check-keys.js` | Checks every language file against `en-GB.json`: missing or extra keys, broken `{placeholders}`, empty values. | Run it after any change (below). |
| `assets/i18n/i18n.js`, `switcher.js`, `boot.js` | The runtime and the language button. Shared with the sister sites. | Never, normally. |

The words that scripts write are in `en-GB.json` too: the official bar
(`official.*`), the update bar (`update.*`), the theme dialog (`theme.*`),
the share dialog (`share.*`) and the language dialog (`language.*`).
The photo captions in `photos.json` are event names and stay as they are in
every language.

### Adding a language

Say Portuguese as spoken in Brazil, `pt-BR`:

1. **Copy `assets/i18n/en-GB.json` to `assets/i18n/pt-BR.json`** and translate the
   values only. Keep every key exactly as it is, and keep anything in braces,
   like `{mode}` or `{language}`, untranslated: it is filled in when the page
   runs. Brand names (GFTV, HelloSpot, HelloSmile, Takagi) stay as they are.
2. **Register it in `assets/i18n/locales.js`**, three lines:
   ```js
   import ptBR from './pt-BR.json' with { type: 'json' };
   export const locales = { /* ... */ 'pt-BR': ptBR };
   export const registry = [
     /* ... */
     { code: 'pt-BR', name: 'Português (Brasil)', dir: 'ltr' },
   ];
   ```
   `name` is the language's name in that language. A regional variant keeps
   its region in brackets at the end, as here: `pt-BR` then shares a row with
   `pt-PT` in the language dialog, with a dropdown to pick between them.
   `dir` is `rtl` for a right-to-left language such as Arabic; add its code
   to `RTL` in `js/text-dir.js` too (see Right-to-left languages below).
   Where the entry goes in the list does not change where it shows in the
   dialog, which is alphabetical; it only matters among a language's own
   variants, where the first is the main one.
   On a phone the language button shows the code in place of the name. If
   the code is long enough to crowd the site name (as `en-SINGLISH` and
   `tl-TAGLISH` are), give the entry a shorter `abbr` for the button
   (`abbr: 'en-SG'`).
3. **Add it to the service worker**: in `sw.js`, add `'/assets/i18n/pt-BR.json',`
   to the `PRECACHE` list beside `en-GB.json`, and raise `VERSION` by one.
4. **Check it**, from `main-site/`:
   ```sh
   node assets/i18n/check-keys.js
   ```
   It lists any key that is missing, extra, empty or has different
   `{placeholders}` from English, and ends with `ok` when there are none.
   Notes headed "same as English" are only reminders to look at.
5. **Look at it**: pick the language with the button in the header and read
   down the page, including the "How to identify" panel at the top and the
   theme dialog. Reload, and it should stay picked.

A reader's language is chosen the first time they visit from their device's
languages, in the device's order of preference: the exact code (`pt-BR`), then
the base language (`pt`), then the closest site language sharing that base:
`pt-BR` gets `pt-PT` and `zh-MO` gets `zh-TW` (it is
Traditional Chinese, like `zh-TW` and `zh-HK`; the same writing system counts
first, then the same region, then the order in `locales.js`). Plain Norwegian
(`no`, `no-NO`) counts as Bokmål, `nb`, as browsers treat it; Nynorsk is `nn`, and Filipino (`fil`, `fil-PH`) counts as Tagalog, `tl`.
Such aliases are in `ALIASES` in `assets/i18n/i18n.js`. Sundanese and Cia-Cia
are main-listed in their own scripts, but their readers mostly read Latin
letters, so a device asking for `su` or `cia` without naming a script gets
`su-Latn` or `cia-Latn` (`LATIN_FIRST` in the same file); one that names the
script (`su-Sund`) gets the script. English has a rule
of its own, checked first (`english()` in the same file): American English
(`en-US`, or any English tag with the region `US`) gets `en-US`, and every
other English (`en`, `en-AU`, `en-SG`, `en-IN` and so on) gets `en-GB`. The
other English variants (Singlish, Pirate, uwu, Braille, Morse code) are never
picked from a device, only by the reader. If the site has
none of them, it is British English, `en-GB`
(in `locales.js`, `<html lang>` on both pages and the manifest), whose words
are in `en-GB.json`; a device asking for an English the site does not have gets
it too. After
they pick one with the button, their choice is kept.

The language dialog lists one row per language in alphabetical order of the
name the row shows, the same in every page language: Latin names A to Z
(ignoring accents and case, so Čeština is among the Cs), then the other
scripts in Unicode's order: Greek, Cyrillic, Hebrew, Arabic, the Indian scripts,
Thai, Lao, Burmese, Korean, Chinese and Japanese. A language's variants keep
their order from `locales.js` in its dropdown.

The language dialog has a search box. It matches any part of a language's own
name; its English names, from `en` in `locales.js` ("bengali", "tagalog",
"traditional chinese"); its name in the page's current language and in
English from the browser (so "chinese" finds 中文); the countries it comes
from, in English and in the page's language ("japan", "sri lanka" for
Tamil, from `regions` or the code); or its code (`en-gb`, `en_gb`, `gb`),
ignoring case and accents. Every word typed must match. Enter picks the first
row left; Escape clears the search, then closes.

**Regional variants.** Languages that share a base code (`en-GB` and `en-US`,
`zh-SG` and `zh-TW`) get one row, "English UK", with a dropdown button at its
far end listing each variant. Tapping the row itself picks the variant in use,
or else the one closest to the reader's device. Nothing extra is needed to set
this up: add the variant to `locales.js` as a language of its own, with its
region in brackets at the end of its `name` (`English (US)`,
`中文（台灣）`). The bracketed part is what the row shows after the language
name. A search that matches only some variants ("us") opens the dropdown on
just those. With the keyboard, → opens a row's variants and ← closes them.

**Right-to-left languages.** Arabic (`ar`, and `ar-PS` for Palestine),
Hebrew (`he`), Malay in Jawi (`ms-Arab`), Persian (`fa`) and Dhivehi (`dv`, in Thaana) are written right to left. Picking one sets `<html dir="rtl">` and the whole
page mirrors: the header, the official bar, the dialogs, the section dots
(which move to the left edge, where a right-to-left reader's scroll bar
would be) and the Takagi chapter (the bowl moves to the left of its words).
This works because the stylesheet uses logical properties
(`inset-inline-end`, `margin-inline-start`, `padding-inline` and so on)
rather than `left` and `right`, and flex and grid follow the writing
direction; keep it that way (section 9 of `../docs/i18n-retrofit-spec.md`).
The 3D scene places the card, ring and bowl over their anchor elements, so it
follows the mirrored layout without changes. The end of `style.css` sets
the small capitals labels without letter spacing in every right-to-left
language (neither script has capitals, and spacing would pull Arabic's joined
letters apart), and Arabic-script headings with more line height.

`js/text-dir.js` sets the direction before first paint, so the page does not
flip as it loads; its `RTL` list must match the `rtl` entries in `locales.js`.
In the language dialog every row is laid out in the page's direction, and
each name runs in its own (`dir="auto"`), so العربية reads correctly on an
English page and English on an Arabic one.

Arabic (both variants), Jawi and Persian are set in Noto Sans Arabic
(`assets/fonts/NotoSansArabic-Variable.woff2`, its Arabic letters only, one
variable file for every weight, SIL OFL, licence beside it), because many
devices' own Arabic fonts lack Jawi's extra letters (ڠ ڤ ݢ ڽ ۏ). Latin words
in those pages, like GFTV and HelloSpot, stay in Proxima Nova. The font is
fetched only on those languages, and is not precached. Hebrew is set the
same way in Noto Sans Hebrew (`assets/fonts/NotoSansHebrew-Variable.woff2`,
Hebrew letters only, 12 KB), fetched only on Hebrew. Dhivehi is set the
same way in Noto Sans Thaana (`assets/fonts/NotoSansThaana-Variable.woff2`,
24 KB), since many devices have no Thaana font at all; Thaana leans by
design, so the slant is not a fake italic.

Two more scripts get their own font, each fetched only on its language:
Dzongkha's Tibetan in Noto Serif Tibetan
(`assets/fonts/NotoSerifTibetan-Regular.woff2`, the regular weight only, 150
KB rather than 730 KB for the variable file; bold is drawn from it, as for
Proxima Nova), with more line height for its stacked letters; and English
(Braille)'s cells in Noto Sans Symbols 2
(`assets/fonts/NotoSansSymbols2-Braille.woff2`, the braille block only, 6 KB).
Plains Cree's syllabics are set the same way in Noto Sans Canadian Aboriginal
(`assets/fonts/NotoSansCanadianAboriginal-Variable.woff2`, syllabics only,
67 KB), fetched only on Plains Cree; Sundanese in Noto Sans Sundanese
(`assets/fonts/NotoSansSundanese-Variable.woff2`, 9 KB) and Old Irish's Ogham
in Noto Sans Ogham (`assets/fonts/NotoSansOgham-Regular.woff2`, 4 KB), each
fetched only on its language, since few devices have either script. Baybayin
is set in Noto Sans Tagalog (`assets/fonts/NotoSansTagalog-Regular.woff2`,
6 KB), fetched on Baybayin and when the language dialog shows its name. Cherokee
and Armenian need no font of their own: Windows, Apple devices and Android all
have them. All are SIL OFL, licences beside them.

Brand names stay in Latin letters inside right-to-left text, and the
browser places them correctly. One thing it cannot place: a Latin run that
ends in punctuation followed by right-to-left script, such as `https://`
before an Arabic or Hebrew word, shows its punctuation on the wrong side.
Write such text so the Latin run ends in a letter (the Arabic, Hebrew,
Jawi, Persian and Dhivehi files say `https://hello.globalfurry.tv`, not a bare `https://`).

### Changing the wording

Edit the value in `en-GB.json` (and the same key in each other language file),
leave the key as it is, raise `VERSION` in `sw.js`, and run `check-keys.js`.
The English inside the HTML is only a fallback for the moment before the
language file loads; keep it in step with `en-GB.json` so the two do not drift.
