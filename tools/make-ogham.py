#!/usr/bin/env python3
"""Writes Old Irish in Ogham from Old Irish in Latin letters.

    python tools/make-ogham.py

Reads main-site/assets/i18n/sga-Latn.json and writes sga.json beside it, the
same words in Ogham, letter for letter, read left to right as Unicode sets it
(Goídelc is ᚛ᚌᚑᚔᚇᚓᚂᚉ᚜):

  b ᚁ  l ᚂ  f ᚃ  s ᚄ  n ᚅ   h ᚆ  d ᚇ  t ᚈ  c ᚉ  q ᚊ
  m ᚋ  g ᚌ  ng ᚍ  z ᚎ  r ᚏ   a ᚐ  o ᚑ  u ᚒ  e ᚓ  i ᚔ   p ᚚ

  - Ogham has no long vowels and no capitals, so á is ᚐ like a, and so on.
  - Letters Old Irish does not use take the nearest: v and w ᚃ, k ᚉ, x ᚉᚄ,
    y ᚔ, j ᚌ.
  - Words in Ogham are a space mark apart ( , which still lets a line break
    there), and each run of Ogham words between punctuation and Latin text is
    framed by the feather marks ᚛ and ᚜, as on the stones.
  - A hyphen inside a word (fo-fúarais, in t-inad) goes.

Kept as they are: brand names and other names written in Latin letters on
every page (KEEP below), {placeholders}, web addresses, punctuation, and
anything that is not a Latin letter (哈喽 on the card).

Run it again after changing any wording in sga-Latn.json, then raise VERSION
in main-site/sw.js. Needs only Python 3.
"""
import json
import re
import unicodedata
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

KEEP = {
    'GFTV', 'HelloSpot', 'HelloSmile', 'HelloEvents', 'Hello', 'Global', 'Furry',
    'Television', 'Takagi', 'Ramen', 'Express', 'Eevee', 'YouTube', 'Telegram',
    'HTTPS', 'QR', 'Singapore',
    'sga',  # the language's code, in the search box's example
}

PROTECTED = re.compile(r'\{\w+\}|https?://\S*|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
# A word, with any hyphens inside it.
WORD = re.compile(r'[A-Za-zÀ-ÖØ-öø-ɏ]+(?:-[A-Za-zÀ-ÖØ-öø-ɏ]+)*')

OGHAM = {
    'b': 'ᚁ', 'l': 'ᚂ', 'f': 'ᚃ', 's': 'ᚄ', 'n': 'ᚅ', 'h': 'ᚆ', 'd': 'ᚇ',
    't': 'ᚈ', 'c': 'ᚉ', 'q': 'ᚊ', 'm': 'ᚋ', 'g': 'ᚌ', 'ng': 'ᚍ', 'z': 'ᚎ',
    'r': 'ᚏ', 'a': 'ᚐ', 'o': 'ᚑ', 'u': 'ᚒ', 'e': 'ᚓ', 'i': 'ᚔ', 'p': 'ᚚ',
    'v': 'ᚃ', 'w': 'ᚃ', 'k': 'ᚉ', 'x': 'ᚉᚄ', 'y': 'ᚔ', 'j': 'ᚌ',
}
SPACE = ' '
OPEN, CLOSE = '᚛', '᚜'


def ogham_word(word):
    plain = ''.join(c for c in unicodedata.normalize('NFD', word.lower())
                    if not unicodedata.combining(c) and c != '-')
    out, i = [], 0
    while i < len(plain):
        if plain[i:i + 2] == 'ng':
            out.append(OGHAM['ng'])
            i += 2
            continue
        if plain[i] not in OGHAM:
            raise SystemExit(f'make-ogham: no Ogham letter for {plain[i]!r} in {word!r}')
        out.append(OGHAM[plain[i]])
        i += 1
    return ''.join(out)


def convert_plain(text):
    # Pieces: ('ogham', letters) or ('text', anything else).
    pieces, pos = [], 0
    for m in WORD.finditer(text):
        if m.start() > pos:
            pieces.append(('text', text[pos:m.start()]))
        word = m.group()
        if word in KEEP:
            pieces.append(('text', word))
        else:
            pieces.append(('ogham', ogham_word(word)))
        pos = m.end()
    if pos < len(text):
        pieces.append(('text', text[pos:]))
    # Runs of Ogham words with only single spaces between them.
    out, run = [], []

    def flush():
        if run:
            out.append(OPEN + SPACE.join(run) + CLOSE)
            run.clear()

    k = 0
    while k < len(pieces):
        kind, s = pieces[k]
        if kind == 'ogham':
            run.append(s)
            # A single space and another Ogham word carry the run on.
            if (k + 2 < len(pieces) and pieces[k + 1] == ('text', ' ')
                    and pieces[k + 2][0] == 'ogham'):
                k += 2
                continue
            flush()
        else:
            out.append(s)
        k += 1
    flush()
    return ''.join(out)


def to_ogham(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'sga-Latn.json').read_text(encoding='utf-8'))
    out = {key: to_ogham(value) for key, value in source.items()}
    path = I18N / 'sga.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
