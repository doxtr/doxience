# doxience

Praxisnahes Handbuch für das **wissenschaftliche Arbeiten und Schreiben an der Hochschule Luzern (HSLU)** auf Basis von:

- **«Eulenskript» (Ausgabe 2023)** — HSLU Wirtschaft (Prof. Dr. Sylvia Bendel Larcher)
- **«Eine wissenschaftliche Arbeit schreiben»** — HSLU Technik & Architektur Bibliothek eBook (`ebookv440190906final.pdf`)

Verfasst in **Schweizer Hochdeutsch (`de-CH`)** mit zweisprachigem DE/EN Abstract, gestaltet mit **`doxtr-theme-hslu`** über **HTML5**, **EPUB3** und **LuaLaTeX PDF** (Hell- und Dunkelausgabe).

## Departementsprofile umschalten

```bash
# Standard: Wirtschaft (Eulenskript 2023, twoside, APA 7th, Abb.-Titel oben)
doxtr build --clean --verify

# Technik & Architektur (T&A eBook, oneside, Abb.-Legende unten, Redlichkeitserklärung)
sphinx-build -b latex -D doxtr_theme_hslu_department=technik-architektur source build/ta-latex

# Informatik (T&A-Basis, oneside, IEEE numerisch)
sphinx-build -b latex -D doxtr_theme_hslu_department=informatik source build/inf-latex

# Ohne HSLU-Logo (strenge Studierendenabgabe)
sphinx-build -b latex -D doxtr_theme_hslu_show_logo=0 source build/nologo-latex
```

## Plots neu erzeugen

```bash
python3 scripts/generate_plots.py
```

Alle Diagramme sind deterministisch (`seed=42`) und werden als gepaarte Hell- und `_dark`-Varianten in `source/assets/plots/` erzeugt.
