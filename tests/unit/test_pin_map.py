"""Pin map and theme: static checks of the generated text (nothing is run in a browser)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "app"))

import pin_map  # noqa: E402
import theme  # noqa: E402


def test_both_languages_render_and_placeholders_are_replaced():
    for lang in ("en", "pt"):
        html = pin_map.render_pin_map_html(lang)
        assert "__SPEC__" not in html and "__VER__" not in html
        assert pin_map.TEXT[lang]["note"] in html or pin_map.TEXT[lang]["note"].replace('"', '\\"') in html
        assert f"maplibre-gl@{pin_map.MAPLIBRE_VERSION}" in html


def test_text_tables_have_the_same_keys():
    assert set(pin_map.TEXT["en"]) == set(pin_map.TEXT["pt"])


def test_page_stores_nothing_and_asks_for_no_location():
    html = pin_map.render_pin_map_html("en")
    for word in ("geolocation", "localStorage", "sessionStorage", "indexedDB", "fetch(", "XMLHttpRequest"):
        assert word not in html


def test_note_says_simulation_and_no_minutes():
    assert "Simulation" in pin_map.TEXT["en"]["note"] and "No minutes" in pin_map.TEXT["en"]["note"]
    assert "Simulação" in pin_map.TEXT["pt"]["note"] and "Sem minutos" in pin_map.TEXT["pt"]["note"]


def test_only_two_script_blocks():
    assert pin_map.render_pin_map_html("pt").count("</script>") == 2


def test_sky_css_is_plain_style_without_external_urls():
    css = theme.sky_css()
    assert css.startswith("<style>") and css.endswith("</style>")
    assert "http" not in css and "url(" not in css
