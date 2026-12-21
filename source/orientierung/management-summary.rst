Management Summary
==================

.. rubric:: Ausgangslage und Problemstellung

Studierende und Forschende der Hochschule Luzern (HSLU) müssen je nach Departement
unterschiedliche formale Richtlinien einhalten. Während die Departemente Wirtschaft
und Soziale Arbeit typischerweise dem *«Eulenskript»* (Ausgabe 2023) mit beidseitigem
A4-Druck, vorangestellten Verzeichnissen und oberhalb platzierten Abbildungs- und
Tabellentiteln folgen :cite:`bendel2023`, verlangt der Leitfaden der Bibliothek
Technik & Architektur ein einseitiges Layout mit Bildlegenden unterhalb der Grafik,
eigenen Kopfzeilen sowie wahlweise APA- oder DIN-Zitation :cite:`arnold2019`. In der
Informatik kommen zusätzlich numerische IEEE-Zitate und Programmcode-Verzeichnisse
hinzu; in der Musik gelten die spezifischen Regeln von *«Zitieren mit Stil!»*
:cite:`hslumus2023`.

.. rubric:: Fragestellung, Ziele und methodisches Vorgehen

Dieses Handbuch beantwortet die Frage, wie sich sämtliche departementsspezifischen
Formvorschriften der HSLU in einer einzigen, reproduzierbaren Dokumentationsquelle
abbilden und automatisch als HTML5, EPUB3 sowie druckfertiges LuaLaTeX-PDF ausgeben
lassen. Methodisch wurden beide Primärleitfäden systematisch ausgewertet, in sechs
konfigurierbare Departementsprofile überführt und anhand deterministisch erzeugter
Visualisierungen (``seed = 42``) aus allen sechs Fachbereichen exemplarisch validiert.

.. rubric:: Wichtigste Ergebnisse und Handlungsempfehlungen

1. **Einheitliche Struktur:** Die verbindliche Dreiteilung in *Orientierungsteil*
   (unnummeriert), *Hauptteil* (arabisch dezimal nummeriert, max. vier Stufen) und
   *Dokumentationsteil* (unnummeriert, Anhang alphabetisch) wird automatisiert erzwungen.
2. **Konfigurierbarer Umschalter:** Über ``doxtr_theme_hslu_department`` in ``conf.py`` lassen sich
   Seitenränder, Druckmodus (``twoside`` / ``oneside``), Zeilenabstand, Zitierstil
   (``apa7`` / ``din`` / ``ieee``), Bildlegenden-Position, Logo-Darstellung und
   Erklärungstyp konsistent umschalten.
3. **Handlungsempfehlung:** Abschlussarbeiten sollten stets als Quellcode-Repository
   (reStructuredText, BibTeX, Python-Plots) gepflegt werden, um Nachvollziehbarkeit,
   Reproduzierbarkeit und fehlerfreie Verzeichnisse sicherzustellen.

.. rubric:: Abstract (Deutsch)

Dieses Praxishandbuch dokumentiert die formalen, sprachlichen und visuellen Grundsätze
für wissenschaftliche Arbeiten an der Hochschule Luzern (HSLU). Es vereint das
Eulenskript 2023 und den T&A-Schreibleitfaden in einem modularen Doxtr-Theme
(``doxtr-theme-hslu``) mit sechs Departementsprofilen. Anhand reproduzierbarer
Python-, TikZ-, D2-, PlantUML-, Mermaid- und Musiknotations-Beispiele wird gezeigt,
wie empirische Ergebnisse, Modelle und Grafiken fachgerecht eingebettet und
interpretiert werden.

.. rubric:: Abstract (English)

This practical handbook codifies the formal, linguistic, and visual standards for
academic writing at Lucerne University of Applied Sciences and Arts (HSLU). It unifies
the *Eulenskript* (2023 edition) and the School of Engineering and Architecture writing
guide inside a configurable Doxtr theme suite (``doxtr-theme-hslu``) offering six
department presets. Reproducible examples using Python, TikZ/PGFPlots, D2, PlantUML,
Mermaid, and music notation demonstrate compliant data visualization across all six
disciplines.
