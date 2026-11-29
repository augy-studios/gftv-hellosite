#!/usr/bin/env python3
"""Writes Cherokee in the syllabary from romanised Cherokee.

    python tools/make-cherokee.py

Reads main-site/assets/i18n/chr-Latn.json and writes chr.json beside it, the
same words in Sequoyah's syllabary (tsalagi is ᏣᎳᎩ, osiyo is ᎣᏏᏲ). The
romanisation is the common one, a syllable for each character of the
syllabary:

  - a e i o u v alone, and each consonant with one of them: ga ge gi go gu
    gv, ha ..., la ..., ma ..., na ..., qua que ..., sa ..., da de di do du
    dv, ta te ti, dla, tla tle ..., tsa tse ..., wa ..., ya ...
  - ka is a syllable of its own (Ꭷ); ko, ku, kv, ke and ki are written as go,
    gu ... (Ꭺ Ꭻ), and to, tu, tv as do, du, dv, since the syllabary has one
    character for both. kwa is qua, ja is tsa.
  - hna (Ꮏ) and nah (Ꮐ) are characters of their own; nah only before a
    consonant or at the end of a word, so nahi is na-hi.
  - s with no vowel after it is Ꮝ (osda is ᎣᏍᏓ).

A word is written in the syllabary only if it is all lower case and every bit
of it is one of these syllables. Everything else is kept as it is: brand
names and other names with a capital letter (GFTV, HelloSpot, Takagi,
Singapore), English words (furry, ramen, noodles), {placeholders}, web
addresses, and anything that is not a Latin letter (哈喽 on the card). The
script lists the lower case words it kept, so a typo in a Cherokee word does
not slip through as Latin letters unnoticed. A full stop after the syllabary
stays a full stop, as Cherokee writes it.

It reads every word back from the syllabary and stops if that does not give
the same romanisation, so chr.json always spells what chr-Latn.json says.

Run it again after changing any wording in chr-Latn.json, then raise VERSION
in main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

PROTECTED = re.compile(r'\{\w+\}|https?://\S*|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[A-Za-zÀ-ÖØ-öø-ɏ]+')
VOWELS = 'aeiouv'

SYLLABARY = (
    'Ꭰa Ꭱe Ꭲi Ꭳo Ꭴu Ꭵv Ꭶga Ꭷka Ꭸge Ꭹgi Ꭺgo Ꭻgu Ꭼgv Ꭽha Ꭾhe Ꭿhi Ꮀho Ꮁhu Ꮂhv '
    'Ꮃla Ꮄle Ꮅli Ꮆlo Ꮇlu Ꮈlv Ꮉma Ꮊme Ꮋmi Ꮌmo Ꮍmu Ᏽmv Ꮎna Ꮏhna Ꮐnah Ꮑne Ꮒni '
    'Ꮓno Ꮔnu Ꮕnv Ꮖqua Ꮗque Ꮘqui Ꮙquo Ꮚquu Ꮛquv Ꮜsa Ꮝs Ꮞse Ꮟsi Ꮠso Ꮡsu Ꮢsv '
    'Ꮣda Ꮤta Ꮥde Ꮦte Ꮧdi Ꮨti Ꮩdo Ꮪdu Ꮫdv Ꮬdla Ꮭtla Ꮮtle Ꮯtli Ꮰtlo Ꮱtlu Ꮲtlv '
    'Ꮳtsa Ꮴtse Ꮵtsi Ꮶtso Ꮷtsu Ꮸtsv Ꮹwa Ꮺwe Ꮻwi Ꮼwo Ꮽwu Ꮾwv Ꮿya Ᏸye Ᏹyi Ᏺyo '
    'Ᏻyu Ᏼyv'
).split()
TO_CHAR = {s[1:]: s[0] for s in SYLLABARY}
TO_LATIN = {s[0]: s[1:] for s in SYLLABARY}
# Other spellings of the same characters.
for v in 'eiouv':
    TO_CHAR.setdefault('k' + v, TO_CHAR['g' + v])
for v in 'ouv':
    TO_CHAR.setdefault('t' + v, TO_CHAR['d' + v])
for v in VOWELS:
    TO_CHAR.setdefault('kw' + v, TO_CHAR['qu' + v])
    TO_CHAR.setdefault('j' + v, TO_CHAR['ts' + v])
LONGEST = max(len(k) for k in TO_CHAR)


def syllables(word):
    """The word's characters, or None if some part is not a syllable."""
    out, i = [], 0
    while i < len(word):
        for n in range(LONGEST, 0, -1):
            piece = word[i:i + n]
            if piece not in TO_CHAR:
                continue
            nxt = word[i + n:i + n + 1]
            # nah and a lone s only where no vowel follows: nahi is na-hi.
            if piece in ('nah', 's') and nxt and nxt in VOWELS:
                continue
            out.append(TO_CHAR[piece])
            i += n
            break
        else:
            return None
    return ''.join(out)


def canonical(word):
    """The romanisation the syllabary gives back, for the round trip."""
    s = syllables(word)
    return ''.join(TO_LATIN[c] for c in s)


kept = set()


def convert_plain(text):
    out, pos = [], 0
    for m in WORD.finditer(text):
        out.append(text[pos:m.start()])
        word = m.group()
        cherokee = syllables(word) if word == word.lower() else None
        if cherokee is None:
            if word == word.lower():
                kept.add(word)
            out.append(word)
        else:
            back = ''.join(TO_LATIN[c] for c in cherokee)
            if syllables(back) != cherokee:
                raise SystemExit(f'make-cherokee: {word!r} does not read back the same')
            out.append(cherokee)
        pos = m.end()
    out.append(text[pos:])
    return ''.join(out)


def to_syllabary(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'chr-Latn.json').read_text(encoding='utf-8'))
    out = {key: to_syllabary(value) for key, value in source.items()}
    path = I18N / 'chr.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')
    if kept:
        print('kept in Latin letters (not Cherokee syllables):', ', '.join(sorted(kept)))


if __name__ == '__main__':
    main()
