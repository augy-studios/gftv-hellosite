#!/usr/bin/env python3
"""Writes Sundanese in Aksara Sunda from Sundanese in Latin letters.

    python tools/make-sundanese.py

Reads main-site/assets/i18n/su-Latn.json and writes su.json beside it, the
same words in the standard Sundanese script (Aksara Sunda Baku), as West Java
teaches it (basa Sunda is ᮘᮞ ᮞᮥᮔ᮪ᮓ):

  - Every consonant carries a, and a vowel sign changes it: i ᮤ, u ᮥ, é ᮦ,
    o ᮧ, e (the pepet) ᮨ, eu ᮩ (ka ᮊ, ki ᮊᮤ, keu ᮊᮩ).
  - A vowel with no consonant before it is written as a vowel letter, inside
    a word too: a ᮃ, i ᮄ, u ᮅ, é ᮆ, o ᮇ, e ᮈ, eu ᮉ (caang is ᮎᮃᮀ).
  - r, l or y between a consonant and a vowel joins the consonant as ᮢ, ᮣ or
    ᮡ (pribadi is ᮕᮢᮤᮘᮓᮤ).
  - At the end of a syllable ng is ᮀ, r is ᮁ and h is ᮂ; any other consonant
    there takes the pamaéh ᮪, which silences its a (tutup is ᮒᮥᮒᮥᮕ᮪).
  - ng, ny, kh and sy are one letter each; eu is one vowel.

Kept as they are: brand names and other names written in Latin letters on
every page (KEEP below), {placeholders}, web addresses, punctuation, and
anything that is not a Latin letter (哈喽 on the card). English words the
Sundanese borrows as they are (furry) are respelled first as they are said
(RESPELL), then written in Aksara Sunda.

Run it again after changing any wording in su-Latn.json, then raise VERSION
in main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

KEEP = {
    'GFTV', 'HelloSpot', 'HelloSmile', 'HelloEvents', 'Hello', 'Global', 'Furry',
    'Television', 'Takagi', 'Ramen', 'Express', 'Eevee', 'YouTube', 'Telegram',
    'HTTPS', 'QR',
    'su',  # the language's code, in the search box's example
}
RESPELL = {
    'furry': 'féri',
    'furmeet': 'férmit',
    'browser': 'brauser',
    'ramen': 'ramén',
}

PROTECTED = re.compile(r'\{\w+\}|https?://\S*|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[A-Za-zÀ-ÖØ-öø-ɏ]+')

LETTER = {
    'k': 'ᮊ', 'q': 'ᮋ', 'g': 'ᮌ', 'ng': 'ᮍ', 'c': 'ᮎ', 'j': 'ᮏ', 'z': 'ᮐ',
    'ny': 'ᮑ', 't': 'ᮒ', 'd': 'ᮓ', 'n': 'ᮔ', 'p': 'ᮕ', 'f': 'ᮖ', 'v': 'ᮗ',
    'b': 'ᮘ', 'm': 'ᮙ', 'y': 'ᮚ', 'r': 'ᮛ', 'l': 'ᮜ', 'w': 'ᮝ', 's': 'ᮞ',
    'x': 'ᮟ', 'h': 'ᮠ', 'kh': 'ᮮ', 'sy': 'ᮯ',
}
VOWEL_LETTER = {'a': 'ᮃ', 'i': 'ᮄ', 'u': 'ᮅ', 'é': 'ᮆ', 'o': 'ᮇ', 'e': 'ᮈ', 'eu': 'ᮉ'}
VOWEL_SIGN = {'a': '', 'i': 'ᮤ', 'u': 'ᮥ', 'é': 'ᮦ', 'o': 'ᮧ', 'e': 'ᮨ', 'eu': 'ᮩ'}
MEDIAL = {'y': 'ᮡ', 'r': 'ᮢ', 'l': 'ᮣ'}
FINAL = {'ng': 'ᮀ', 'r': 'ᮁ', 'h': 'ᮂ'}
PAMAEH = '᮪'
# Accented letters a writer may use for these vowels.
PLAIN = str.maketrans({'è': 'é', 'ê': 'e', 'á': 'a', 'í': 'i', 'ú': 'u', 'ó': 'o'})


def sounds(word):
    out, i = [], 0
    while i < len(word):
        two = word[i:i + 2]
        if two in ('eu', 'ng', 'ny', 'kh', 'sy'):
            out.append(two)
            i += 2
        else:
            out.append(word[i])
            i += 1
    return out


def sundanese_word(word):
    units = sounds(word.lower().translate(PLAIN))
    vowel = lambda k: k < len(units) and units[k] in VOWEL_SIGN
    out = []
    i = 0
    while i < len(units):
        u = units[i]
        if u in VOWEL_SIGN:
            out.append(VOWEL_LETTER[u])
            i += 1
        elif u not in LETTER:
            raise SystemExit(f'make-sundanese: no Sundanese letter for {u!r} in {word!r}')
        elif vowel(i + 1):
            out.append(LETTER[u] + VOWEL_SIGN[units[i + 1]])
            i += 2
        elif (u not in ('ng', 'ny', 'r', 'h', 'y') and i + 1 < len(units)
              and units[i + 1] in MEDIAL and vowel(i + 2)):
            out.append(LETTER[u] + MEDIAL[units[i + 1]] + VOWEL_SIGN[units[i + 2]])
            i += 3
        elif u in FINAL:
            out.append(FINAL[u])
            i += 1
        else:
            out.append(LETTER[u] + PAMAEH)
            i += 1
    return ''.join(out)


def convert_plain(text):
    out, pos = [], 0
    for m in WORD.finditer(text):
        out.append(text[pos:m.start()])
        word = m.group()
        if word in KEEP:
            out.append(word)
        else:
            out.append(sundanese_word(RESPELL.get(word.lower(), word)))
        pos = m.end()
    out.append(text[pos:])
    return ''.join(out)


def to_sundanese(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'su-Latn.json').read_text(encoding='utf-8'))
    out = {key: to_sundanese(value) for key, value in source.items()}
    path = I18N / 'su.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
