"""Letter-level repairs: keyboard variants, invisible marks and tatweel."""

from __future__ import annotations

#: Letters other Arabic-script keyboards produce where Arabic itself uses a different
#: code point. Typing on a Persian or Urdu layout gives these by accident.
LOOKALIKES = {
    "\u06a9": "\u0643",  # ARABIC LETTER KEHEH -> ARABIC LETTER KAF
    "\u06cc": "\u064a",  # ARABIC LETTER FARSI YEH -> ARABIC LETTER YEH
    "\u06be": "\u0647",  # ARABIC LETTER HEH DOACHASHMEE -> ARABIC LETTER HEH
    "\u06c1": "\u0647",  # ARABIC LETTER HEH GOAL -> ARABIC LETTER HEH
    "\u06d2": "\u064a",  # ARABIC LETTER YEH BARREE -> ARABIC LETTER YEH
    "\u06c0": "\u0647",  # ARABIC LETTER HEH WITH YEH ABOVE -> ARABIC LETTER HEH
}

#: Characters that carry no visible text and are usually typing debris.
INVISIBLE = "\u200b\u200c\u200d\u200e\u200f\u061c\u00ad"

TATWEEL = "\u0640"

ARABIC_INDIC = {ord(c): str(i) for i, c in enumerate("\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669")}
EXTENDED_ARABIC_INDIC = {ord(c): str(i) for i, c in enumerate("\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9")}


def to_ascii_digits(text: str) -> str:
    """Convert Arabic-Indic and Extended Arabic-Indic digits to ASCII digits.

    Only the digits change. Letters, marks and everything else are returned as is.
    """
    return text.translate(ARABIC_INDIC).translate(EXTENDED_ARABIC_INDIC)


def fix_variants(text: str, digits: bool = False) -> str:
    """Fold keyboard-variant letters to their Arabic forms and drop invisible debris.

    Persian and Urdu keyboards produce ``\u06a9`` and ``\u06cc`` where Arabic text uses
    ``\u0643`` and ``\u064a``; the two look identical on screen but do not match in
    search, sorting or string comparison. Tatweel (``\u0640``) and zero-width or bidi
    marks are removed because they are almost always typing debris.

    With ``digits=True`` Arabic-Indic digits (``\u0660``-``\u0669``) and Extended
    Arabic-Indic digits (``\u06f0``-``\u06f9``) become ASCII digits.
    """
    out = []
    for char in text:
        if char in INVISIBLE or char == TATWEEL:
            continue
        out.append(LOOKALIKES.get(char, char))
    cleaned = "".join(out)
    if digits:
        cleaned = to_ascii_digits(cleaned)
    return cleaned
