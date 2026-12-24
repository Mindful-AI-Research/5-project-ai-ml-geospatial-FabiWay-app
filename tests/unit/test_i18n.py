"""Interface strings: both languages complete, no empty text, English is the default."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "app"))

from i18n import DEFAULT_LANG, STRINGS, t  # noqa: E402


def test_default_language_is_english():
    assert DEFAULT_LANG == "en"


def test_both_languages_have_exactly_the_same_keys():
    assert set(STRINGS["en"]) == set(STRINGS["pt"])


def test_no_empty_strings():
    for lang, table in STRINGS.items():
        for key, text in table.items():
            assert text.strip(), f"{lang}.{key} is empty"


def test_unknown_language_falls_back_to_english_and_unknown_key_to_itself():
    assert t("xx", "title") == STRINGS["en"]["title"]
    assert t("en", "no_such_key") == "no_such_key"


def test_required_notices_are_present_in_both_languages():
    assert "Conversion into minutes was not performed" in STRINGS["en"]["method_minutes"]
    assert "Conversão em minutos não realizada" in STRINGS["pt"]["method_minutes"]
    for lang in ("en", "pt"):
        assert "radia" in STRINGS[lang]["disclaimer"].lower()


def test_brand_name_and_tagline_are_present():
    assert STRINGS["en"]["title"] == "FabiWay" == STRINGS["pt"]["title"]
    assert "sky is the limit" in STRINGS["en"]["tagline"]
    assert "céu é o limite" in STRINGS["pt"]["tagline"]


def test_no_unapproved_numeric_values_appear_in_interface_text():
    forbidden = ("400 m", "500 m", "800 m", "1000 m", "3.6", "4.8", "5.4", "3,6", "4,8", "5,4")
    for table in STRINGS.values():
        for text in table.values():
            assert not any(token in text for token in forbidden)
