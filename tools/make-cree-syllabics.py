#!/usr/bin/env python3
"""Writes Plains Cree in syllabics from Plains Cree in Latin letters.

    python tools/make-cree-syllabics.py

Reads main-site/assets/i18n/crk-Latn.json, written in the Standard Roman
Orthography (SRO), and writes crk.json beside it in Plains Cree syllabics, the
western way (nêhiyawêwin is ᓀᐦᐃᔭᐍᐏᐣ, tânisi is ᑖᓂᓯ). SRO and syllabics spell
the same sounds, letter for letter:

  - A consonant and the vowel after it are one syllable (ta ᑕ, tâ ᑖ, ti ᑎ,
    tî ᑏ, to ᑐ, tô ᑑ, tê ᑌ); the long vowels' circumflex becomes a dot.
    SRO's e is always ê.
  - A consonant then w then a vowel is one syllable with the w dot after it
    (kwa ᑿ, êkwa ᐁᑿ); w and a vowel alone is ᐘ ᐚ and so on.
  - A vowel with no consonant before it stands alone (a ᐊ, ê ᐁ).
  - A consonant with no vowel after it is a final: p ᑊ, t ᐟ, c ᐨ, k ᐠ,
    m ᒼ, n ᐣ, s ᐢ, y ᐩ, w ᐤ.
  - h is always the final ᐦ, before a vowel too (nêhiyaw is ᓀᐦᐃᔭᐤ), and hk at
    the end of a word is ᕽ (mâmawôpiwinihk is ᒫᒪᐎᐱᐏᓂᕽ).
  - The hyphen after a preverb or prefix goes (kika-wâpamitin is ᑭᑲᐚᐸᒥᑎᐣ),
    and a full stop after Cree is ᙮.

Only words written all in lower case SRO letters (a â c e ê h i î k m n o ô p
s t w y) are Cree. Everything else is kept as it is: brand names and other
names with a capital letter (GFTV, HelloSpot, Takagi, Singapore), English
words with letters SRO does not have (furry, ramen, noodles), {placeholders},
web addresses, and anything that is not a Latin letter (哈喽 on the card). So
write the Cree in crk-Latn.json in lower case, even at the start of a
sentence, and do not borrow an English word spelled only with SRO letters
(chicken, chopsticks): it would be turned into syllabics too.

Run it again after changing any wording in crk-Latn.json, then raise VERSION
in main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

# A web address, a domain, or a {placeholder}: copied as it is.
PROTECTED = re.compile(r'\{\w+\}|https?://\S+|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[^\W\d_]+')
CREE = re.compile(r'[acehikmnopstwyâêîô]+')

VOWELS = ['ê', 'i', 'î', 'o', 'ô', 'a', 'â']
COLUMN = {v: n for n, v in enumerate(VOWELS)}
COLUMN['e'] = COLUMN['ê']

# Each row in the order of VOWELS: ê i î o ô a â.
ROWS = {
    '':   'ᐁᐃᐄᐅᐆᐊᐋ',
    'p':  'ᐯᐱᐲᐳᐴᐸᐹ',
    't':  'ᑌᑎᑏᑐᑑᑕᑖ',
    'c':  'ᒉᒋᒌᒍᒎᒐᒑ',
    'k':  'ᑫᑭᑮᑯᑰᑲᑳ',
    'm':  'ᒣᒥᒦᒧᒨᒪᒫ',
    'n':  'ᓀᓂᓃᓄᓅᓇᓈ',
    's':  'ᓭᓯᓰᓱᓲᓴᓵ',
    'y':  'ᔦᔨᔩᔪᔫᔭᔮ',
    'w':  'ᐍᐏᐑᐓᐕᐘᐚ',
    'pw': 'ᐻᐽᐿᑁᑃᑅᑇ',
    'tw': 'ᑘᑚᑜᑞᑠᑢᑤ',
    'cw': 'ᒓᒕᒗᒙᒛᒝᒟ',
    'kw': 'ᑵᑷᑹᑻᑽᑿᒁ',
    'mw': 'ᒭᒯᒱᒳᒵᒷᒹ',
    'sw': 'ᓷᓹᓻᓽᓿᔁᔃ',
    'yw': 'ᔰᔲᔴᔶᔸᔺᔼ',
}
# Unicode has nwê, nwa and nwâ only; nwi, nwî, nwo, nwô are n then wi and so on.
NW = {'ê': 'ᓊ', 'a': 'ᓌ', 'â': 'ᓎ'}
FINAL = {'p': 'ᑊ', 't': 'ᐟ', 'c': 'ᐨ', 'k': 'ᐠ', 'm': 'ᒼ', 'n': 'ᐣ', 's': 'ᐢ',
         'y': 'ᐩ', 'w': 'ᐤ', 'h': 'ᐦ'}
HK = 'ᕽ'
FULL_STOP = '᙮'


def syllabics_word(word):
    """One Cree word in SRO, in syllabics."""
    out = []
    i = 0
    n = len(word)
    vowel = lambda k: k < n and word[k] in COLUMN
    while i < n:
        c = word[i]
        if c in COLUMN:
            out.append(ROWS[''][COLUMN[c]])
            i += 1
        elif c == 'h':
            if word[i:] == 'hk':
                out.append(HK)
                break
            out.append(FINAL['h'])
            i += 1
        elif c != 'w' and i + 2 < n and word[i + 1] == 'w' and vowel(i + 2):
            v = word[i + 2]
            if c == 'n':
                if v in NW:
                    out.append(NW[v])
                else:
                    out += [FINAL['n'], ROWS['w'][COLUMN[v]]]
            else:
                out.append(ROWS[c + 'w'][COLUMN[v]])
            i += 3
        elif vowel(i + 1):
            out.append(ROWS[c][COLUMN[word[i + 1]]])
            i += 2
        else:
            out.append(FINAL[c])
            i += 1
    return ''.join(out)


def convert_plain(text):
    """Text with no addresses or placeholders in it."""
    pieces = []  # (text, is_cree)
    pos = 0
    for m in WORD.finditer(text):
        if m.start() > pos:
            pieces.append((text[pos:m.start()], False))
        word = m.group()
        if CREE.fullmatch(word):
            pieces.append((syllabics_word(word), True))
        else:
            pieces.append((word, False))
        pos = m.end()
    if pos < len(text):
        pieces.append((text[pos:], False))
    out = []
    for k, (piece, is_cree) in enumerate(pieces):
        after_cree = k > 0 and pieces[k - 1][1]
        if piece == '-' and after_cree and k + 1 < len(pieces) and pieces[k + 1][1]:
            continue  # kika-wâpamitin is one word in syllabics
        if after_cree and piece.startswith('.'):
            piece = FULL_STOP + piece[1:]
        out.append(piece)
    return ''.join(out)


def to_syllabics(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'crk-Latn.json').read_text(encoding='utf-8'))
    out = {key: to_syllabics(value) for key, value in source.items()}
    path = I18N / 'crk.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
