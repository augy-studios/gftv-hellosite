#!/usr/bin/env python3
"""Writes Turkish in Armenian letters (Armeno-Turkish) from Turkish.

    python tools/make-armeno-turkish.py

Reads main-site/assets/i18n/tr.json and writes tr-Armn.json beside it: the
same Turkish in the Armenian alphabet, as Armenian presses printed Turkish
before 1928 (Hayatar Türkçe). The letters have their Western Armenian values,
which is how Armeno-Turkish was read:

  a ա   b պ   c ճ   ç չ   d տ   e է   f ֆ   g կ   ğ ղ   h հ   ı ը   i ի
  j ժ   k ք   l լ   m մ   n ն   o օ   ö էօ  p փ   r ր   s ս   ş շ   t թ
  u ու  ü իւ  v վ   y յ   z զ

  - â after k, g or l is եա, the palatal a (Efkâr is Էֆքեար); elsewhere â
    is ա, î is ի and û is ու.
  - A capital becomes an Armenian capital (Türkçe is Թիւրքչէ), and a word in
    capitals stays in capitals (ŞİMDİ is ՇԻՄՏԻ).
  - A full stop after Armenian letters is the Armenian full stop ։.

Kept as they are: brand names and other names written in Latin letters on
every page (KEEP below), {placeholders}, web addresses, and anything that is
not a Latin letter (哈喽 on the card). A suffix after an apostrophe is
Turkish, so GFTV'nin is GFTV'նին. English words the Turkish borrows as they
are (furry) are given by hand in SPELLED, as they are said.

Run it again after changing any wording in tr.json, then raise VERSION in
main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

KEEP = {
    'GFTV', 'HelloSpot', 'HelloSmile', 'HelloEvents', 'Hello', 'Global', 'Furry',
    'Television', 'Takagi', 'Ramen', 'Express', 'Eevee', 'YouTube', 'Telegram',
    'HTTPS', 'QR',
    'tr',  # the language's code, in the search box's example
}
SPELLED = {
    'furry': 'ֆէօրրի',
    'furmeet': 'ֆէօրմիթ',
}

PROTECTED = re.compile(r'\{\w+\}|https?://\S*|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[A-Za-zÀ-ÖØ-öø-ɏ]+')

LETTERS = {
    'a': 'ա', 'b': 'պ', 'c': 'ճ', 'ç': 'չ', 'd': 'տ', 'e': 'է', 'f': 'ֆ',
    'g': 'կ', 'ğ': 'ղ', 'h': 'հ', 'ı': 'ը', 'i': 'ի', 'j': 'ժ', 'k': 'ք',
    'l': 'լ', 'm': 'մ', 'n': 'ն', 'o': 'օ', 'ö': 'էօ', 'p': 'փ', 'r': 'ր',
    's': 'ս', 'ş': 'շ', 't': 'թ', 'u': 'ու', 'ü': 'իւ', 'v': 'վ', 'y': 'յ',
    'z': 'զ', 'â': 'ա', 'î': 'ի', 'û': 'ու',
    # Not Turkish, but in loanwords and names now and then.
    'q': 'ք', 'w': 'վ', 'x': 'քս',
}
TURKISH_LOWER = str.maketrans({'I': 'ı', 'İ': 'i'})


def armenian_word(word):
    lower = word.translate(TURKISH_LOWER).lower()
    capitals = len(word) > 1 and word == word.upper() and word != lower
    out = []
    for i, c in enumerate(lower):
        if c not in LETTERS:
            raise SystemExit(f'make-armeno-turkish: no Armenian letter for {c!r} in {word!r}')
        a = LETTERS[c]
        if c == 'â' and i > 0 and lower[i - 1] in 'kgl':
            a = 'եա'
        if not capitals and word[i].isupper():
            a = a[0].upper() + a[1:]
        out.append(a)
    result = ''.join(out)
    return result.upper() if capitals else result


def convert_plain(text):
    out = []
    pos = 0
    last_armenian = False
    for m in WORD.finditer(text):
        between = text[pos:m.start()]
        if last_armenian and between.startswith('.'):
            between = '։' + between[1:]
        out.append(between)
        word = m.group()
        if word in KEEP:
            out.append(word)
            last_armenian = False
        else:
            spelled = SPELLED.get(word.lower())
            if spelled and word[0].isupper():
                spelled = spelled[0].upper() + spelled[1:]
            out.append(spelled or armenian_word(word))
            last_armenian = True
        pos = m.end()
    rest = text[pos:]
    if last_armenian and rest.startswith('.'):
        rest = '։' + rest[1:]
    out.append(rest)
    return ''.join(out)


def to_armenian(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'tr.json').read_text(encoding='utf-8'))
    out = {key: to_armenian(value) for key, value in source.items()}
    path = I18N / 'tr-Armn.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
