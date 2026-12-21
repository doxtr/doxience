.. hslu-appendix::

Anhang
======

Departements-Konfigurationsmatrix
---------------------------------

:numref:`tab-anhang-csv` lädt die vollständige Konfigurationsmatrix aller sechs
HSLU-Departemente direkt aus der externen CSV-Datei ``departemente_daten.csv`` über
``doxtr-smart-table`` — ein Beispiel für wartungsfreie Datentabellen ohne manuelle
Duplikation.

.. _tab-anhang-csv:

.. smart-table:: Vollständige Konfigurationsmatrix der sechs HSLU-Departementsprofile
   :file: departemente_daten.csv

.. rubric:: Beispielkonfiguration (``conf.py``)

.. code-block:: python
   :caption: Minimalbeispiel zum Umschalten zwischen Departementen

   extensions = ["doxtr_theme_hslu", "sphinxcontrib.bibtex"]
   language = "de"
   bibtex_bibfiles = ["references.bib"]

   # Profil wählen: wirtschaft | technik-architektur | informatik |
   #                soziale-arbeit | design-film-kunst | musik
   doxtr_theme_hslu_department = "technik-architektur"

   # Optionale Einzel-Überschreibungen:
   doxtr_theme_hslu_citation_style = "din"          # apa7 | din | ieee
   doxtr_theme_hslu_show_logo = False               # True (Standard) oder False für Abgaben
   doxtr_theme_hslu_margins = {"left": "30mm"}      # Einzelne Ränder anpassen
   doxtr_theme_hslu_line_spacing = 1.4

Vollständige Datentabelle (BFS-Muster)
--------------------------------------

Umfangreiche Grunddatentabellen werden gemäss Eulenskript §3.3.1 in den Anhang
ausgelagert, um den Lesefluss im Hauptteil nicht zu unterbrechen :cite:`bendel2023`.
:numref:`tab-anhang-studierende` zeigt die vollständige Entwicklung nach
Lehrgangskategorie.

.. _tab-anhang-studierende:

.. list-table:: Entwicklung der Studierendenzahlen an der HSLU Wirtschaft (in Personen)
   :header-rows: 1
   :widths: 44 14 14 14 14

   * - Studienform (Stichtag 15.10.)
     - 2013
     - 2014
     - 2015
     - Differenz
   * - Bachelor of Science
     - 1'618
     - 1'559
     - 1'505
     - -113
   * - Master of Science
     - 371
     - 396
     - 451
     - +80
   * - MAS (Master of Advanced Studies)
     - 935
     - 914
     - 941
     - +6
   * - DAS / CAS (Weiterbildung)
     - 1'240
     - 1'436
     - 1'527
     - +287

.. hslu-source:: Fact Sheets der Departemente 2015 (HSLU Wirtschaft), dargestellt in Bendel Larcher (2023, S. 19).
   :adapted:

Interviewleitfaden und KI-Hilfsmittelverzeichnis
------------------------------------------------

Die folgenden Leitfragen strukturierten die vier anonymisierten Fachgespräche (I1–I4):

1. Welche formalen Mängel treten bei studentischen Abschlussarbeiten am häufigsten auf?
2. Wie unterscheiden sich die Erwartungen an Visualisierungen im jeweiligen Departement?
3. Welche Rolle spielen Literaturverwaltungssysteme (Zotero, Citavi, BibTeX) und KI-Werkzeuge?

.. _tab-ki-verzeichnis:

.. list-table:: Muster für ein transparentes KI-Hilfsmittelverzeichnis
   :header-rows: 1
   :widths: 22 24 22 32

   * - Werkzeug / Modell
     - Version / Anbieter
     - Einsatzbereich
     - Verifikationsmassnahme
   * - Sprachmodell (Beispiel)
     - Modell-ID, Stand 2026
     - Struktur-Feedback, Korrekturlesen
     - Vollständige inhaltliche und quellenkritische Prüfung
   * - Code-Assistent (Beispiel)
     - IDE-Erweiterung
     - Plot-Skripte (Matplotlib / SciPy)
     - Deterministische Ausführung (``seed = 42``) und Review
