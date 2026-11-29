#!/usr/bin/env python3
"""Writes Rusyn in Latin letters from Rusyn in Cyrillic.

    python tools/make-rusyn-latin.py

Reads two files in main-site/assets/i18n and writes one beside each:

  rue.json     Carpathian Rusyn (Prešov standard)   ->  rue-Latn.json
  rue-RS.json  Pannonian Rusyn (Vojvodina)          ->  rue-Latn-RS.json

romanised letter for letter in the scholarly way, with Slovak-style letters
since Rusyn in Latin letters is mostly read in Slovakia (Русиньскый is
Rusyn'skŷj, Руски is Ruski):

  а a   б b   в v   г h   ґ g   д d   е e   є je  ё jo  ж ž   з z   и y
  ы ŷ   і i   ї ji  й j   к k   л l   м m   н n   о o   п p   р r   с s
  т t   у u   ӱ ü   ф f   х ch  ц c   ч č   ш š   щ šč  ю ju  я ja
  ь '   ъ (left out)

ŷ keeps ы apart from и (y). Pannonian Rusyn has no і or ы, and its и is a
plain i, so there и is i. A capital stays a capital (Хоснованя is
Chosnovanja), and a word in capitals stays in capitals (ТЕПЕРЬ is TEPER').
Anything that is not Cyrillic, such as GFTV, {placeholders} and web
addresses, is kept as it is.

A word mixing Cyrillic and Latin letters stops the script: a Latin a typed
for a Cyrillic а looks the same but reads wrong. Run it again after changing
any wording in rue.json or rue-RS.json, then raise VERSION in
main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

LETTERS = {
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'h', 'ґ': 'g', 'д': 'd', 'е': 'e',
    'є': 'je', 'ё': 'jo', 'ж': 'ž', 'з': 'z', 'и': 'y', 'ы': 'ŷ', 'і': 'i',
    'ї': 'ji', 'й': 'j', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o',
    'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ӱ': 'ü', 'ф': 'f',
    'х': 'ch', 'ц': 'c', 'ч': 'č', 'ш': 'š', 'щ': 'šč', 'ю': 'ju', 'я': 'ja',
    'ь': "'", 'ъ': '',
}
PAIRS = [
    ('rue.json', 'rue-Latn.json', {}),
    ('rue-RS.json', 'rue-Latn-RS.json', {'и': 'i'}),
]
CYRILLIC_WORD = re.compile(r'[Ѐ-ӿ]+')
WORD = re.compile(r'\w+')
CYRILLIC = re.compile(r'[Ѐ-ӿ]')
LATIN = re.compile(r'[A-Za-z]')


def latin_word(word, letters):
    capitals = len(word) > 1 and word == word.upper() and word != word.lower()
    out = []
    for c in word:
        lower = c.lower()
        if lower not in letters:
            raise SystemExit(f'make-rusyn-latin: no Latin letters for {c!r} in {word!r}')
        latin = letters[lower]
        if c != lower and not capitals and latin:
            latin = latin[0].upper() + latin[1:]
        out.append(latin)
    result = ''.join(out)
    return result.upper() if capitals else result


def to_latin(text, letters=LETTERS):
    for word in WORD.findall(text):
        if CYRILLIC.search(word) and LATIN.search(word):
            raise SystemExit(f'make-rusyn-latin: {word!r} mixes Cyrillic and Latin letters')
    return CYRILLIC_WORD.sub(lambda m: latin_word(m.group(), letters), text)


def main():
    for source_name, out_name, changes in PAIRS:
        letters = {**LETTERS, **changes}
        source = json.loads((I18N / source_name).read_text(encoding='utf-8'))
        out = {key: to_latin(value, letters) for key, value in source.items()}
        path = I18N / out_name
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
