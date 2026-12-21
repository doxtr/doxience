"""Quality and compliance tests for ``doxience-dev``."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
PLOTS = SOURCE / "assets" / "plots"

EXPECTED_PLOT_STEMS = (
    "wirtschaft_regression",
    "wirtschaft_verteilung",
    "ta_messreihe_fft",
    "ta_raum_energie",
    "informatik_ml_eval",
    "informatik_komplexitaet",
    "soziale_arbeit_likert",
    "soziale_arbeit_netzwerk",
    "dfk_farb_kontrast",
    "musik_akustik_spektrum",
)


def test_swiss_high_german_no_eszett() -> None:
    """Swiss High German (de-CH) prose must never contain German eszett."""
    offenders: list[str] = []
    for rst in sorted(SOURCE.rglob("*.rst")):
        text = rst.read_text(encoding="utf-8")
        if "\u00df" in text:
            offenders.append(str(rst.relative_to(ROOT)))
    assert offenders == [], f"Found German eszett in Swiss High German RST files: {offenders}"


def test_exact_eulenskript_structure() -> None:
    index_txt = (SOURCE / "index.rst").read_text(encoding="utf-8")
    assert ".. hslu-titlepage::" in index_txt
    assert ".. hslu-frontmatter::" in index_txt
    assert ".. hslu-mainmatter::" in index_txt
    assert ".. hslu-backmatter::" in index_txt

    pos_front = index_txt.index(":caption: Orientierungsteil")
    pos_main = index_txt.index(":caption: Hauptteil")
    pos_back = index_txt.index(":caption: Dokumentationsteil")
    assert pos_front < pos_main < pos_back

    # Verify required chapters in exact order
    expected_entries = [
        "orientierung/management-summary",
        "orientierung/vorwort",
        "orientierung/verzeichnisse",
        "hauptteil/01-einleitung",
        "hauptteil/02-grundlagen",
        "hauptteil/03-methodik",
        "hauptteil/04-ergebnisse-visualisierungen",
        "hauptteil/05-diskussion-ausblick",
        "dokumentation/literaturverzeichnis",
        "dokumentation/anhang",
        "dokumentation/erklaerung",
    ]
    positions = [index_txt.index(e) for e in expected_entries]
    assert positions == sorted(positions)
    for rel in expected_entries:
        assert (SOURCE / f"{rel}.rst").is_file()


def test_all_paired_plots_exist() -> None:
    for stem in EXPECTED_PLOT_STEMS:
        light = PLOTS / f"{stem}.png"
        dark = PLOTS / f"{stem}_dark.png"
        assert light.is_file() and light.stat().st_size > 5_000, f"Missing/empty {light}"
        assert dark.is_file() and dark.stat().st_size > 5_000, f"Missing/empty {dark}"


def test_dark_mode_plot_ink_and_rst_typography() -> None:
    plot_script = (ROOT / "scripts" / "generate_plots.py").read_text(encoding="utf-8")
    assert '"#0F141C" if dark else "#FFFFFF"' in plot_script
    grundlagen = (SOURCE / "hauptteil" / "02-grundlagen.rst").read_text(encoding="utf-8")
    assert "(`de-CH`)" not in grundlagen
