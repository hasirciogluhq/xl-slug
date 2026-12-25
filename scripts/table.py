#!/usr/bin/env python3
# Writes table.xl: the ASCII spelling of Latin, Greek and Cyrillic letters. Letters with accents come from the Unicode
# decompositions of this Python (unicodedata), the others from the lists below.
import unicodedata

LETTERS = {
    # Latin letters Unicode does not decompose.
    "æ": "ae", "œ": "oe", "ø": "o", "ß": "ss", "ð": "d", "đ": "d", "þ": "th", "ł": "l", "ħ": "h", "ı": "i", "ŋ": "ng",
    "ŧ": "t", "ĸ": "k", "ə": "e", "ɓ": "b", "ɗ": "d", "ƙ": "k", "ƴ": "y", "ǝ": "e", "ŀ": "l", "ŉ": "n", "ơ": "o", "ư": "u",
    # Greek.
    "α": "a", "β": "v", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "i", "θ": "th", "ι": "i", "κ": "k", "λ": "l", "μ": "m",
    "ν": "n", "ξ": "x", "ο": "o", "π": "p", "ρ": "r", "σ": "s", "ς": "s", "τ": "t", "υ": "y", "φ": "f", "χ": "ch", "ψ": "ps",
    "ω": "o",
    # Cyrillic: Russian, Ukrainian, Belarusian, Bulgarian, Serbian, Macedonian.
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts",
    "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya", "і": "i", "ї": "yi",
    "є": "ye", "ґ": "g", "ў": "u", "ђ": "dj", "ј": "j", "љ": "lj", "њ": "nj", "ћ": "c", "џ": "dz", "ѓ": "gj", "ќ": "kj",
    "ѕ": "dz",
}
RANGES = [(0x80, 0x24f), (0x370, 0x3ff), (0x1e00, 0x1eff), (0x2070, 0x209f), (0xfb00, 0xfb06), (0xff10, 0xff5a)]

table = {}
for low, spelling in LETTERS.items():
    table[ord(low)] = spelling
    up = low.upper()
    if len(up) == 1 and up != low and low not in "ıς":
        table[ord(up)] = spelling[:1].upper() + spelling[1:]
table[ord("ẞ")] = "SS"
for first, last in RANGES:
    for cp in range(first, last + 1):
        if cp in table:
            continue
        # U+00AA and the superscripts are compatibility forms, so NFKD; what stays besides the marks must be plain.
        base = [c for c in unicodedata.normalize("NFKD", chr(cp)) if not unicodedata.combining(c)]
        plain = "".join(c if ord(c) < 128 else table.get(ord(c), "?") for c in base)
        if plain.isascii() and plain.isalnum():
            table[cp] = plain

rows = [f'Spelling {{ cp: {cp:#06x}, ascii: "{table[cp]}" }}' for cp in sorted(table)]
with open("src/table.xl", "w", newline="\n") as out:
    out.write("// The ASCII spelling of Latin, Greek and Cyrillic letters, in code point order. Written by scripts/table.py.\n\n")
    out.write("export struct Spelling { cp: u32, ascii: str }\n\n")
    out.write(f"export const SPELLINGS: [Spelling; {len(rows)}] = [\n")
    lines = [", ".join(rows[i:i + 3]) for i in range(0, len(rows), 3)]
    out.write("".join(f"    {line}{',' if i + 1 < len(lines) else ''}\n" for i, line in enumerate(lines)))
    out.write("]\n")
