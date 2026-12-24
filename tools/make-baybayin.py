#!/usr/bin/env python3
"""Writes Tagalog in Baybayin from Tagalog in Latin letters.

    python tools/make-baybayin.py

Reads main-site/assets/i18n/tl.json and writes tl-Tglg.json beside it, the
same words in Baybayin, the script Tagalog was written in before Latin
letters (Tagalog is ᜆᜄᜎᜓᜄ᜔). It follows the modern, reformed spelling, which
writes every sound, so a reader can tell bata from bantay:

  - Every consonant carries a, and a kudlit changes it: above for e or i ᜒ,
    below for o or u ᜓ (ba ᜊ, bi ᜊᜒ, bu ᜊᜓ).
  - A consonant with no vowel after it takes the krus-kudlit ᜔, which silences
    its a (bantay is ᜊᜈ᜔ᜆᜌ᜔). Before the 1600s it was left out altogether.
  - A vowel with no consonant before it is a letter of its own, inside a word
    too: a ᜀ, e or i ᜁ, o or u ᜂ (tao is ᜆᜂ).
  - ng is one letter, ᜅ. The words ng and mga are written as they are said,
    nang ᜈᜅ᜔ and manga ᜋᜅ.
  - r has its own letter ᜍ, as modern writers use it; older texts write d ᜇ
    for both.
  - A comma is ᜵ and a full stop ᜶. Other punctuation stays as it is.

Kept as they are: brand names and other names written in Latin letters on
every page (KEEP below, and Takagi Ramen), {placeholders}, web addresses, numbers, and anything
that is not a Latin letter (哈喽 on the card). English words the Tagalog
borrows as they are (link, browser) are respelled first as Filipinos say them
(RESPELL), then written in Baybayin.

The script stops on a word with a letter Baybayin does not have (c, f, j, q,
v, x, z), or with a doubled letter Tagalog would not write (ee, ll), since it
must be English: add it to RESPELL. Other English words (site, link) pass
unnoticed, so look for those by eye.

Run it again after changing any wording in tl.json, then raise VERSION in
main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

KEEP = {
    'GFTV', 'HelloSpot', 'HelloSmile', 'HelloEvents', 'OneLink', 'Hello', 'Global',
    'Furry', 'Television', 'Takagi', 'Express', 'Eevee', 'YouTube',
    'Telegram', 'HTTPS', 'QR',
    'tl',  # the language's code, in the search box's example
    'pangalanmo',  # the example page name, which must be plain a-z
}
RESPELL = {
    # Tagalog words not written as they are said
    'mga': 'manga', 'ng': 'nang', 'hal': 'halimbawa',
    # English words, and names, as Filipinos say them
    'address': 'adres', 'app': 'ap', 'authenticator': 'otentikeytor', 'badge': 'bads',
    'browser': 'brawser', 'camera': 'kamera', 'card': 'kard', 'channel': 'tsanel',
    'chat': 'tsat', 'chopsticks': 'tsapstiks', 'click': 'klik', 'code': 'kowd',
    'commissions': 'komisyons', 'con': 'kon', 'convention': 'konbensyon',
    'counter': 'kawnter', 'device': 'dibays', 'download': 'dawnlowd', 'email': 'imeyl',
    'fandom': 'pandom', 'feature': 'pitsur', 'furcon': 'perkon', 'furmeet': 'permit',
    'furry': 'peri', 'fursuiter': 'persuter', 'gyoza': 'gyosa', 'hi': 'hay',
    'iced': 'ays', 'media': 'midya', 'meet': 'mit', 'mode': 'mowd', 'name': 'neym',
    'news': 'nyus', 'noodles': 'nudels', 'out': 'awt', 'padlock': 'padlak',
    'page': 'peyds', 'passkey': 'paski', 'phone': 'pown', 'plush': 'plas',
    'privacy': 'praybasi', 'reload': 'rilowd', 'report': 'riport', 'scan': 'skan',
    'scroll': 'skrol', 'shop': 'syap', 'sign': 'sayn', 'singapore': 'singgapor',
    'site': 'sayt', 'slash': 'slas', 'social': 'sosyal', 'spot': 'spat',
    'subscription': 'subskripsyon', 'take': 'teyk', 'tea': 'ti', 'team': 'tim',
    'tier': 'tir', 'tray': 'trey', 'two': 'tu', 'update': 'apdeyt',
    'website': 'websayt',
}

PROTECTED = re.compile(
    r'Takagi Ramen|\{\w+\}|https?://\S*|\d+(?:[.,]\d+)+|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[A-Za-zÀ-ÖØ-öø-ɏ]+')
NOT_TAGALOG = re.compile(r'([dlprst])\1|ee')

LETTER = {
    'k': 'ᜃ', 'g': 'ᜄ', 'ng': 'ᜅ', 't': 'ᜆ', 'd': 'ᜇ', 'n': 'ᜈ', 'p': 'ᜉ',
    'b': 'ᜊ', 'm': 'ᜋ', 'y': 'ᜌ', 'r': 'ᜍ', 'l': 'ᜎ', 'w': 'ᜏ', 's': 'ᜐ', 'h': 'ᜑ',
}
VOWEL_LETTER = {'a': 'ᜀ', 'e': 'ᜁ', 'i': 'ᜁ', 'o': 'ᜂ', 'u': 'ᜂ'}
KUDLIT = {'a': '', 'e': '\u1712', 'i': '\u1712', 'o': '\u1713', 'u': '\u1713'}
KRUS_KUDLIT = '\u1714'
PUNCTUATION = str.maketrans({',': '᜵', '.': '᜶'})
# Accented letters a writer may use to mark stress.
PLAIN = str.maketrans('áàâéèêíìîóòôúùû', 'aaaeeeiiiooouuu')


def baybayin_word(word):
    plain = word.lower().translate(PLAIN)
    if NOT_TAGALOG.search(plain):
        raise SystemExit(f'make-baybayin: {word!r} looks English, add it to RESPELL')
    units = re.findall(r'ng|.', plain)
    out = []
    i = 0
    while i < len(units):
        u = units[i]
        if u in VOWEL_LETTER:
            out.append(VOWEL_LETTER[u])
        elif u not in LETTER:
            raise SystemExit(f'make-baybayin: no Baybayin letter for {u!r} in {word!r}, add the word to RESPELL')
        elif i + 1 < len(units) and units[i + 1] in KUDLIT:
            out.append(LETTER[u] + KUDLIT[units[i + 1]])
            i += 1
        else:
            out.append(LETTER[u] + KRUS_KUDLIT)
        i += 1
    return ''.join(out)


def convert_plain(text):
    # An abbreviation's full stop does not end a sentence.
    text = re.sub(r'\b(hal)\.', r'\1', text)
    out, pos = [], 0
    for m in WORD.finditer(text):
        out.append(text[pos:m.start()].translate(PUNCTUATION))
        word = m.group()
        if word in KEEP:
            out.append(word)
        else:
            out.append(baybayin_word(RESPELL.get(word.lower(), word)))
        pos = m.end()
    out.append(text[pos:].translate(PUNCTUATION))
    return ''.join(out)


def to_baybayin(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'tl.json').read_text(encoding='utf-8'))
    out = {key: to_baybayin(value) for key, value in source.items()}
    path = I18N / 'tl-Tglg.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
