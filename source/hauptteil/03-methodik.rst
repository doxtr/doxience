.. _sec-methodik:

Methodik
========

Forschungsprozess, Zeitplanung und Literaturverwaltung
------------------------------------------------------

Der Arbeitsprozess einer wissenschaftlichen Abschlussarbeit gliedert sich nach dem
T&A-Leitfaden in sieben aufeinanderfolgende Phasen — von der Orientierung und
Planung bis zur Korrektur und Abgabe :cite:`arnold2019`. Ein realistischer Zeitplan
mit Pufferzeiten für Überarbeitung und Gegenlesen ist dabei entscheidend
(:numref:`fig-roadmap`).

.. _fig-roadmap:

.. roadmap::
   :file: thesis_zeitplan.csv
   :title: Exemplarischer Zeitplan einer HSLU-Master-Thesis (Herbstsemester 2026)

.. hslu-source:: Phasenmodell gemäss Arnold et al. (2019, S. 23), zeitliche Planung eigene Darstellung.
   :adapted:

Für die technische Umsetzung im *Single-Source-Verfahren* zeigt
:numref:`fig-pipeline` den automatisierten Publikationsfluss von strukturierten
Quellen und Daten bis zu den drei Zielformaten PDF, HTML5 und EPUB3.

.. _fig-pipeline:

.. d2:: forschungsprozess.d2
   :caption: Reproduzierbare Doxtr-Publikationspipeline (Quelltext zu PDF, HTML5 und EPUB3)
   :width: 94%

.. hslu-source:: Eigene Darstellung (2026).

Ergänzend veranschaulicht :numref:`fig-literatur-flow` den Prüf- und
Verwaltungszyklus wissenschaftlicher Quellen mit Mermaid.

.. _fig-literatur-flow:

.. mermaid::
   :caption: Ablaufdiagramm zur Literaturrecherche und Quellenprüfung

   flowchart LR
     A[Suchbegriffe ableiten] --> B[Datenbanken & Kataloge]
     B --> C{Quelle glaubwürdig?}
     C -- ja --> D[In BibTeX erfassen]
     C -- nein --> A
     D --> E[Exzerpt & Seitenangabe]
     E --> F[Zitat im Text prüfen]

Quantitative und qualitative Forschungsmethoden
-----------------------------------------------

Die Wahl der Methode folgt zwingend der Forschungsfrage :cite:`arnold2019,mayring1999`.
Während **qualitative Verfahren** (z. B. Experteninterviews, Einzelfall- oder
Dokumentenanalysen) Bedeutungen und Wirkungszusammenhänge explorativ erschliessen,
messen **quantitative Verfahren** (z. B. Experimente, Befragungen, Ökonometrie)
Merkmalsausprägungen statistisch.

Für lineare Regressionsmodelle in der Wirtschaftsforschung gilt beispielsweise das
OLS-Modell (:eq:`eq-ols`):

.. math::
   :label: eq-ols

   y_i = \beta_0 + \beta_1 x_i + \varepsilon_i, \qquad \varepsilon_i \sim \mathcal{N}(0, \sigma^2)

Zur Frequenzanalyse technischer Messreihen kommt die diskrete Fourier-Transformation
(:eq:`eq-dft`) zum Einsatz:

.. math::
   :label: eq-dft

   X_k = \sum_{n=0}^{N-1} x_n \, e^{-i 2 \pi k n / N}, \qquad k = 0, \dots, N-1

Reproduzierbare Visualisierungs- und Tabellenstandards
------------------------------------------------------

Illustrationen werden in **Tabellen (Tab.)** und **Abbildungen (Abb.)** getrennt
:cite:`bendel2023`. Alle Darstellungen sind fortlaufend zu nummerieren, im Fliesstext
ausdrücklich zu kommentieren und mit Quellenangaben zu versehen, sobald Werte oder
Grafiken aus Fremdquellen übernommen oder angepasst wurden.

Fehlen in statistischen Tabellen einzelne Zahlenwerte, gelten in der Schweiz die
einheitlichen Zeichen des Bundesamts für Statistik :cite:`bfs2025zeichen`
(:numref:`tab-bfs-zeichen`).

.. _tab-bfs-zeichen:

.. list-table:: Verbindliche BFS-Zeichen für leere oder spezielle Tabellenzellen
   :header-rows: 1
   :widths: 15 85

   * - Zeichen
     - Bedeutung gemäss Bundesamt für Statistik (BFS)
   * - ``X``
     - Entfällt aus Datenschutzgründen.
   * - ``()``
     - Entfällt, weil statistisch nicht sicher genug (zu kleine Fallzahl).
   * - ``...``
     - Zahl unbekannt, weil (noch) nicht erhoben oder (noch) nicht berechnet.
   * - ``*``
     - Entfällt, weil trivial oder Begriff nicht anwendbar.
   * - ``-``
     - Gerundete Zahl steht für den exakten Wert absolut null.

.. hslu-source:: Bundesamt für Statistik (2025), zitiert in Bendel Larcher (2023, S. 19).
   :adapted:
