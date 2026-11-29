#!/usr/bin/env python3
"""Writes Cia-Cia in Hangul from Cia-Cia in Latin letters.

    python tools/make-cia-hangul.py

Reads main-site/assets/i18n/cia-Latn.json and writes cia.json beside it, the
same words in Hangul, spelled the way the Cia-Cia Hangul textbooks of Baubau
spell them (Bahasa Cia-Cia is 바하사 찌아찌아, indau miano Cia-Cia is 인다우
미아노 찌아찌아):

  - k t p c, which Cia-Cia says without a puff of air, are the tense letters
    ㄲ ㄸ ㅃ ㅉ; b d g j are ㅂ ㄷ ㄱ ㅈ, s is ㅅ, h is ㅎ, m n are ㅁ ㄴ.
  - a e i o u are ㅏ ㅔ ㅣ ㅗ ㅜ, and every vowel is a syllable of its own, so
    vowels side by side are written apart (cia is 찌아, not 쨔).
  - r and l are both ㄹ, but l after a vowel is ㄹㄹ (ulu is 울루, klasik
    끌라식), as Korean writes it, so the two stay apart.
  - The nasal of mb, nd, ngk and the like closes the syllable before it
    (sabangka is 사방까, momondo 모몬도); at the start of a word it stands on
    its own (mbule is 음불레). ng between vowels is ㅇ on both sides (bangi
    would be 방이).
  - y and w before a vowel make ㅑ ㅖ ㅛ ㅠ and ㅘ ㅞ ㅟ ㅝ.
  - Indonesian loanwords keep their final consonants: m n ng l k p t close the
    syllable (ㅁ ㄴ ㅇ ㄹ ㄱ ㅂ ㅅ), h at the end of a syllable is not written
    (teh is 떼), and any other consonant takes ㅡ (situs is 시뚜스).
  - A hyphen between two Hangul words goes (Cia-Cia is 찌아찌아).

Kept as they are: brand names and other names written in Latin letters on every
page (KEEP below), {placeholders}, web addresses, and anything that is not a
Latin letter (哈喽 on the card). English words the Latin text borrows as they
are (furry, browser) are given in Hangul by hand, in SPELLED, since their
spelling does not follow Cia-Cia's.

Run it again after changing any wording in cia-Latn.json, then raise VERSION
in main-site/sw.js. Needs only Python 3.
"""
import json
import re
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / 'main-site' / 'assets' / 'i18n'

# Names that stay in Latin letters, matched with their capitals.
KEEP = {
    'GFTV', 'HelloSpot', 'HelloSmile', 'HelloEvents', 'Hello', 'Global', 'Furry',
    'Television', 'Takagi', 'Express', 'Eevee', 'YouTube', 'Telegram',
    'HTTPS', 'QR', 'HP',
}

# English words used as they are in the Latin text, in Hangul the Korean way.
SPELLED = {
    'furry': '퍼리',
    'furmeet': '퍼밋',
    'fandom': '팬덤',
    'browser': '브라우저',
    'ramen': '라멘',
    'gyoza': '교자',
    'lemon': '레몬',
    'oke': '오케이',
}

# A web address, a domain, or a {placeholder}: copied as it is.
PROTECTED = re.compile(r'\{\w+\}|https?://\S+|[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+(?<![.-])')
WORD = re.compile(r'[A-Za-z]+')

# ------------------------------------------------------------- jamo

LEAD = {c: i for i, c in enumerate('ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ')}
VOWEL = {c: i for i, c in enumerate('ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ')}
TAIL = {c: i for i, c in enumerate(' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ')}

ONSET = {
    'b': 'ㅂ', 'bh': 'ㅂ', 'c': 'ㅉ', 'd': 'ㄷ', 'dh': 'ㄷ', 'f': 'ㅍ', 'g': 'ㄱ',
    'h': 'ㅎ', 'j': 'ㅈ', 'k': 'ㄲ', 'l': 'ㄹ', 'm': 'ㅁ', 'n': 'ㄴ', 'ng': 'ㅇ',
    'p': 'ㅃ', 'q': 'ㄲ', 'r': 'ㄹ', 's': 'ㅅ', 't': 'ㄸ', 'v': 'ㅂ', 'z': 'ㅈ',
}
CODA = {'m': 'ㅁ', 'n': 'ㄴ', 'ng': 'ㅇ', 'l': 'ㄹ', 'k': 'ㄱ', 'p': 'ㅂ', 't': 'ㅅ'}
NASAL = {'m', 'n', 'ng'}
VOWELS = {'a': 'ㅏ', 'e': 'ㅔ', 'i': 'ㅣ', 'o': 'ㅗ', 'u': 'ㅜ'}
WITH_Y = {'a': 'ㅑ', 'e': 'ㅖ', 'i': 'ㅣ', 'o': 'ㅛ', 'u': 'ㅠ'}
WITH_W = {'a': 'ㅘ', 'e': 'ㅞ', 'i': 'ㅟ', 'o': 'ㅝ', 'u': 'ㅜ'}


class Syllable:
    def __init__(self, lead, vowel, tail=' '):
        self.lead, self.vowel, self.tail = lead, vowel, tail

    def __str__(self):
        return chr(0xAC00 + (LEAD[self.lead] * 21 + VOWEL[self.vowel]) * 28 + TAIL[self.tail])


def sounds(word):
    """The word's letters as sounds: ng, bh and dh are one, x is k s."""
    out, i = [], 0
    while i < len(word):
        two = word[i:i + 2]
        if two in ('ng', 'bh', 'dh'):
            out.append(two)
            i += 2
        elif word[i] == 'x':
            out += ['k', 's']
            i += 1
        else:
            out.append(word[i])
            i += 1
    return out


def lone(sound):
    """A consonant that has no vowel to sit on."""
    if sound == 'y':
        return Syllable('ㅇ', 'ㅣ')
    if sound == 'w':
        return Syllable('ㅇ', 'ㅜ')
    if sound in NASAL:
        return Syllable('ㅇ', 'ㅡ', CODA[sound])
    return Syllable(ONSET[sound], 'ㅡ')


def hangul_word(word):
    """One word of Cia-Cia in Latin letters, in Hangul."""
    parts = sounds(word.lower())
    out = []
    i = 0
    first = True
    while i < len(parts):
        # The consonants (and glides) up to the next vowel.
        j = i
        while j < len(parts) and parts[j] not in VOWELS:
            j += 1
        cluster = parts[i:j]
        if j == len(parts):
            # After the last vowel: a coda, then anything left on its own.
            rest = cluster
            if rest and out and rest[0] in CODA and out[-1].tail == ' ':
                out[-1].tail = CODA[rest[0]]
                rest = rest[1:]
            for s in rest:
                if s == 'h':
                    continue
                out.append(lone(s))
            break
        vowel = parts[j]
        glide = None
        if cluster and cluster[-1] in ('y', 'w'):
            glide = cluster.pop()
        onset = cluster.pop() if cluster else None
        # What comes before the onset closes the last syllable, or stands alone.
        if cluster and not first and out and out[-1].tail == ' ' and cluster[0] in CODA:
            out[-1].tail = CODA[cluster.pop(0)]
        for s in cluster:
            if s == 'h' and not first:
                continue
            out.append(lone(s))
        # l shows on both sides of a syllable break, ng only between vowels.
        if (glide is None and out and out[-1].tail == ' '
                and (onset == 'l' or (onset == 'ng' and not cluster))):
            out[-1].tail = CODA[onset]
        lead = ONSET[onset] if onset else 'ㅇ'
        if glide == 'y':
            v = WITH_Y[vowel]
        elif glide == 'w':
            v = WITH_W[vowel]
        else:
            v = VOWELS[vowel]
        out.append(Syllable(lead, v))
        first = False
        i = j + 1
    return ''.join(str(s) for s in out)


# ------------------------------------------------------------- text


def convert_plain(text):
    """Text with no addresses or placeholders in it."""
    pieces = []  # (text, is_hangul)
    pos = 0
    for m in WORD.finditer(text):
        if m.start() > pos:
            pieces.append((text[pos:m.start()], False))
        word = m.group()
        if word in KEEP:
            pieces.append((word, False))
        elif word.lower() in SPELLED:
            pieces.append((SPELLED[word.lower()], True))
        else:
            pieces.append((hangul_word(word), True))
        pos = m.end()
    if pos < len(text):
        pieces.append((text[pos:], False))
    # A hyphen between two Hangul words goes: Cia-Cia is 찌아찌아.
    out = []
    for k, (piece, is_hangul) in enumerate(pieces):
        if (piece == '-' and 0 < k < len(pieces) - 1
                and pieces[k - 1][1] and pieces[k + 1][1]):
            continue
        out.append(piece)
    return ''.join(out)


def to_hangul(text):
    out, pos = [], 0
    for m in PROTECTED.finditer(text):
        out.append(convert_plain(text[pos:m.start()]))
        out.append(m.group())
        pos = m.end()
    out.append(convert_plain(text[pos:]))
    return ''.join(out)


def main():
    source = json.loads((I18N / 'cia-Latn.json').read_text(encoding='utf-8'))
    out = {key: to_hangul(value) for key, value in source.items()}
    path = I18N / 'cia.json'
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'wrote {path.relative_to(I18N.parent.parent.parent)}')


if __name__ == '__main__':
    main()
