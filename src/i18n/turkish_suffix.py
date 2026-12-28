"""Turkish case suffixes for person names inserted into translated texts.

Turkish suffixes change with the last vowel and the last letter of the name they follow, so a
translation cannot contain them literally. tr-TR texts mark them with ``~`` right after the
variable, e.g. ``{winner}, {loser}~i yendi``. After formatting, the marker becomes the right
suffix: ``Li Wei, Zhang Han'ı yendi``.
"""

import re

_VOWELS = "aıoueiöü"
_BACK = "aıou"
_NARROW = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}
_VOICELESS = "fstkçşhpx"
_PLAIN = str.maketrans("âîûáàéèíìóòúùǐǎěǒǔǚ", "aiuaaeeiioouuiaeouü")
_MARKER = re.compile(r"([^\W\d_]+)~(den|de|le|in|i|e)\b")


def _suffix(word: str, kind: str) -> str:
    plain = word.replace("I", "ı" if any(c in "ığşĞŞ" for c in word) else "i").lower().translate(_PLAIN)
    last_vowel = next((c for c in reversed(plain) if c in _VOWELS), "e")
    ends_with_vowel = plain[-1] in _VOWELS
    wide = "a" if last_vowel in _BACK else "e"
    narrow = _NARROW[last_vowel]

    if kind == "e":
        return ("y" if ends_with_vowel else "") + wide
    if kind == "i":
        return ("y" if ends_with_vowel else "") + narrow
    if kind == "in":
        return ("n" if ends_with_vowel else "") + narrow + "n"
    if kind == "le":
        return ("y" if ends_with_vowel else "") + "l" + wide
    consonant = "t" if plain[-1] in _VOICELESS else "d"
    return consonant + wide + ("n" if kind == "den" else "")


def apply_turkish_suffixes(text: str) -> str:
    if "~" not in text:
        return text
    return _MARKER.sub(lambda m: f"{m[1]}'{_suffix(m[1], m[2])}", text)


__all__ = ["apply_turkish_suffixes"]
