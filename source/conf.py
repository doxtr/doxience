# Configuration file for doxience (HSLU Scientific Writing Handbook)

import os

project = "Wissenschaftliches Arbeiten und Schreiben"
copyright = "2026, Hochschule Luzern · Doxtr Science Handbook"
author = "Doxtr Science Autorenkollektiv"

version = "0.1.0"
release = "0.1.0"

language = "de"

extensions = [
    "doxtr_theme_hslu",
    "sphinxcontrib.bibtex",
    "sphinx.ext.mathjax",
    "sphinx.ext.todo",
    "sphinxcontrib.plantuml",
    "sphinxcontrib.mermaid",
    "sphinxcontrib.tikz",
    "doxtr_d2",
    "doxtr_roadmap",
    "doxtr_data_core",
    "doxtr_smart_table",
    "doxtr_music",
    "sphinx_design",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- HSLU Department Preset & Metadata ---------------------------------------
doxtr_theme_hslu_department = "wirtschaft"  # Override via -D doxtr_theme_hslu_department=...
doxtr_theme_hslu_show_logo = True           # Override via -D doxtr_theme_hslu_show_logo=0 for strict submission
doxtr_theme_hslu_enforce_hierarchy = "warn"
doxtr_theme_hslu_explicit_toc = True
doxtr_image_exclude_patterns = ["hslu_logo_*.png", "*_dark.png"]

doxtr_theme_hslu_document_meta = {
    "title": "Wissenschaftliches Arbeiten und Schreiben an der Hochschule Luzern",
    "subtitle": "Praxishandbuch nach Eulenskript 2023 und T&A-Leitfaden mit fachspezifischen Visualisierungen",
    "program": "Master of Science / Departementsübergreifender Leitfaden",
    "work_type": "Wissenschaftliches Handbuch & Referenzvorlage",
    "date": "21. Dezember 2026",
    "learning_group": "HSLU-Referenzgruppe 2026",
    "authors": [
        {
            "name": "Doxtr Science Autorenkollektiv",
            "address": "Suurstoffi 1, 6343 Rotkreuz / Zentralstrasse 9, 6002 Luzern",
            "phone": "+41 41 228 41 11",
            "email": "science@doxtr.example.ch",
        }
    ],
    "supervisors": [
        {
            "name": "Referenzredaktion Wissenschaftliches Schreiben",
            "role": "Fachliche Koordination",
            "address": "Hochschule Luzern, Bibliothek & Schreibzentrum",
            "phone": "+41 41 228 41 00",
            "email": "bibliothek@hslu.example.ch",
        }
    ],
    "partner": "Doxtr Open Documentation Ecosystem",
    "cover_credit": "Titelgestaltung: Schweizer Minimalismus-Raster (doxtr-theme-hslu, eigene Darstellung).",
}

# -- BibTeX ------------------------------------------------------------------
bibtex_bibfiles = ["references.bib"]

# -- LaTeX Output ------------------------------------------------------------
latex_documents = [
    (
        "index",
        "doxience.tex",
        project,
        author,
        "manual",
    ),
]

# -- Numbering ---------------------------------------------------------------
numfig = True
numfig_format = {
    "figure": "Abb. %s",
    "table": "Tab. %s",
    "code-block": "Listing %s",
    "section": "Kap. %s",
}

# -- HTML / EPUB -------------------------------------------------------------
html_theme = "doxtr_hslu"
html_static_path = ["_static"]
html_theme_options = {
    "repo_url": "https://github.com/doxtr/doxience",
    "navigation_depth": 4,
}

epub_theme = "doxtr_epub_hslu"
epub_basename = "doxience"
epub_title = project
epub_author = author
epub_copyright = copyright

# -- Diagrams & TikZ ---------------------------------------------------------
if os.path.isfile("/usr/share/plantuml/plantuml.jar"):
    plantuml = "java -Djava.awt.headless=true -jar /usr/share/plantuml/plantuml.jar"
plantuml_output_format = "svg"
plantuml_latex_output_format = "png"

tikz_proc_suite = "ImageMagick"
tikz_latex_preamble = r"""
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\pgfplotsset{every axis legend/.append style={fill=none, text=., draw=.!50}}
\definecolor{hsluCurveA}{HTML}{2563EB}
\definecolor{hsluCurveB}{HTML}{DC2626}
"""
tikz_transparent = True

mermaid_output_format = "png"
mermaid_params = [
    "-p",
    os.path.join(os.path.dirname(__file__), "puppeteer-config.json"),
]

doxtr_roadmap_figure = True
doxtr_smart_table_interactive = False
todo_include_todos = False

# -- MathJax -----------------------------------------------------------------
math_numfig = True
math_eqref_format = "Gl. ({number})"
