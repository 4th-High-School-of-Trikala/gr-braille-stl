import re
import unicodedata
from typing import List
import __main__
import os

from locales import Locale
import dsv_loader

def remove_diacritics(text: str, allowlist) -> str:
    allowed = {
        unicodedata.normalize("NFC", word).casefold()
        for word in allowlist
    }

    def transform(match):
        word = match.group(0)
        normalized_word = unicodedata.normalize("NFC", word)

        if normalized_word.lower() in allowed:
            return word

        decomposed = unicodedata.normalize("NFD", word)
        without_diacritics = "".join(
            char
            for char in decomposed
            if unicodedata.category(char) != "Mn"
        )

        return unicodedata.normalize("NFC", without_diacritics)

    return re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE).sub(transform, text)

def map_start(text: str, locale: Locale) -> str:
    maps_path = os.path.join(os.path.dirname(__main__.__file__), "../maps/gr/diacritics_whitelist.txt")
    allowlist = dsv_loader.load(maps_path)

    return remove_diacritics(text, allowlist)

def map_end(char_list: List[str], locale: Locale) -> str:
    return char_list
