.. _sec-grundlagen:

Grundlagen
==========

Wissenschaftlichkeit und Gütekriterien
--------------------------------------

Eine wissenschaftliche Arbeit stellt methodisch gewonnenes Wissen sachlich,
transparent und intersubjektiv überprüfbar dar :cite:`arnold2019,friedrichs1990`.
Die moralischen, methodischen und formalen Grundsätze greifen dabei ineinander:

- **Redlichkeit und Transparenz:** Fremde Gedanken, Daten, Abbildungen und KI-gestützte
  Vorarbeiten werden ausnahmslos deklariert :cite:`hslu2015plagiat`.
- **Objektivität und Falsifizierbarkeit:** Hypothesen werden so formuliert, dass sie
  anhand empirischer Daten bestätigt oder verworfen werden können :cite:`popper1989`.
- **Reproduzierbarkeit:** Alle Parameter, Datensätze, Skripte und Messbedingungen
  werden lückenlos dokumentiert, sodass Dritte zu denselben Ergebnissen gelangen.
- **Validität und Reliabilität:** Das Messinstrument misst tatsächlich das
  beabsichtigte Konstrukt (Gültigkeit) und liefert unter identischen Bedingungen
  stabile Resultate (Verlässlichkeit) :cite:`friedrichs1990`.

Formale Vorgaben aller sechs HSLU-Departemente
----------------------------------------------

Das Paket ``doxtr-theme-hslu`` bündelt die formalen Vorgaben der sechs
HSLU-Departemente über den zentralen Konfigurationsschalter ``doxtr_theme_hslu_department``.
:numref:`tab-departemente` stellt die sechs vordefinierten Profile gegenüber.

.. _tab-departemente:

.. list-table:: Übersicht der sechs HSLU-Departementsprofile in ``doxtr-theme-hslu``
   :header-rows: 1
   :widths: 18 16 11 12 11 10 10 12

   * - Departement
     - Leitfaden-Basis
     - Druckmodus
     - Zeilenabst.
     - Abb.-Leg.
     - Verzeichn.
     - Zitierstil
     - Erklärung
   * - Wirtschaft
     - Eulenskript 2023
     - ``twoside``
     - 1.30
     - oben
     - vorn
     - APA 7th
     - Eidesstattlich
   * - Technik & Architektur
     - T&A eBook
     - ``oneside``
     - 1.35
     - unten
     - hinten
     - APA 7th / DIN
     - Redlichkeit
   * - Informatik
     - T&A eBook
     - ``oneside``
     - 1.30
     - unten
     - hinten
     - IEEE
     - Redlichkeit
   * - Soziale Arbeit
     - Eulenskript 2023
     - ``twoside``
     - 1.40
     - oben
     - vorn
     - APA 7th
     - Eidesstattlich
   * - Design Film Kunst
     - T&A / Editorial
     - ``twoside``
     - 1.35
     - unten
     - hinten
     - DIN
     - Redlichkeit
   * - Musik
     - *Zitieren mit Stil!*
     - ``oneside``
     - 1.35
     - unten
     - hinten
     - APA 7th
     - Redlichkeit

.. hslu-source:: Eigene Synthese aus Eulenskript 2023 und HSLU T&A Bibliothek eBook.
   :adapted:

Über den Basisschalter hinaus lassen sich sämtliche Einzelparameter — etwa
``doxtr_theme_hslu_show_logo``, ``doxtr_theme_hslu_citation_style``,
``doxtr_theme_hslu_print_mode``, ``doxtr_theme_hslu_figure_caption_position``,
``doxtr_theme_hslu_margins`` oder ``doxtr_theme_hslu_line_spacing`` —
gezielt in ``conf.py`` übersteuern (siehe Anhang A).

.. note::

   **Hinweis zum HSLU-Logo:** Gemäss den gedruckten Studierendenrichtlinien darf das
   offizielle Logo der HSLU W bzw. T&A bei studentischen Prüfungsarbeiten nicht
   verwendet werden :cite:`bendel2023,arnold2019`. In ``doxtr-theme-hslu`` ist das
   Standardlogo für digitale Handbücher und Dokumentationen aktiviert und kann mit
   ``doxtr_theme_hslu_show_logo = False`` vollständig ausgeblendet oder über ``html_logo`` bzw.
   ``latex_logo`` durch ein eigenes Logo ersetzt werden.

Zitierstandards, Rechtsquellen und KI-Deklaration
-------------------------------------------------

Die Vorgaben für wörtliche und sinngemässe Zitate stützen sich im Standardfall auf die
**American Psychological Association (APA, 7th Edition)** :cite:`apa2020`, ergänzt um
das angepasste **DIN-Fussnotensystem** für Architektur und Innenarchitektur sowie
**IEEE** für Informatik und Ingenieurwesen.

.. rubric:: Wörtliches Zitat (kurz, bis 40 Wörter)

Frischherz und Sprenger halten fest, dass in der Konzeptionsphase festgelegt wird,
welche Bild- und Textelemente eingesetzt werden und welche Funktion sie erfüllen
(vgl. :cite:`bendel2023`). Wörtliche Zitate stehen im Fliesstext zwischen
Anführungs- und Schlusszeichen und enthalten *immer* eine exakte Seitenangabe.

.. rubric:: Längeres wörtliches Zitat (Blockzitat ab 40 Wörtern)

Längere Übernahmen werden ohne Anführungszeichen eingerückt, einzeilig und um einen
Schriftgrad kleiner gesetzt :cite:`bendel2023,arnold2019`:

   Zentral für die kritische Diskursanalyse ist, dass sie sich nicht auf eine Analyse
   der in Diskursen verwendeten Sprache beschränken will. Vielmehr richtet sie ihr
   Hauptaugenmerk darauf, was in einer bestimmten Gesellschaft zu einer bestimmten
   Zeit als Wahrheit gilt, was in dieser Gesellschaft überhaupt gesagt werden kann und
   mit welchen Strategien der Sagbarkeitsraum eingeschränkt oder aber auch ausgeweitet
   werden kann. (Niehr, 2014, S. 52, zit. in :cite:`bendel2023`)

.. rubric:: Besondere Quellenarten

:numref:`tab-zitierbeispiele` fasst den Unterschied zwischen ``hslu_apa7``,
``hslu_din`` und ``hslu_ieee`` sowie die Behandlung spezieller Schweizer Quellenarten
zusammen.

.. _tab-zitierbeispiele:

.. list-table:: Vergleich der Quellenangaben nach Zitierstil und Medientyp
   :header-rows: 1
   :widths: 22 40 38

   * - Medientyp
     - APA 7th DE-CH (``hslu_apa7``)
     - DIN / IEEE (``hslu_din`` / ``hslu_ieee``)
   * - Monografie
     - ``Bendel Larcher, S. (2023). Eulenskript. HSLU Wirtschaft.``
     - DIN: ``Nachname, Vorname: Titel. Ort: Verlag, Jahr.``
   * - Zeitschriftenartikel
     - Ohne ``S.``: *Forschung & Lehre*, *22*\ (10), 808–809 :cite:`poerksen2015`.
     - IEEE: ``[1] B. Pörksen, «...,» vol. 22, no. 10, pp. 808–809, 2015.``
   * - Schweizer Rechtserlass
     - Bundesgesetz über den Datenschutz [DSG], SR 235.1 :cite:`dsg2020`.
     - Identische Erstnennung inkl. Datum und SR-Nummer; danach Kürzel.
   * - Norm / Standard
     - SIA (2018), SIA 118/262 :cite:`sia2018`.
     - DIN mit Ort/Aufrufdatum; IEEE mit Standard-ID.
   * - Interview (anonymisiert)
     - ``(I1, Interview, Zeile 42–48)`` + Eintrag im Interviewverzeichnis.
     - Bei <= 2 Interviews Integration ins Literaturverzeichnis.
   * - Generative KI
     - Modell, Version, Anbieter, Datum und Prompt offenlegen (Anhang C).
     - Identische Transparenzpflicht gemäss HSLU-Redlichkeitserklärung.

Wissenschaftssprache, Verständlichkeit und Schweizer Orthografie
----------------------------------------------------------------

Wissenschaftliche Sprache erfüllt vier Kernforderungen: **Präzision**,
**Begriffsidentität**, **Sachorientierung** sowie **geschlechtergerechte
Formulierung** :cite:`bendel2023,hslu2020sprache,bk2009gender`. Auf ein generisches
Maskulinum mit Generalklausel wird ausdrücklich verzichtet; stattdessen kommen
Paarformen (*Autorinnen und Autoren*), neutrale Begriffe (*Studierende*,
*Fachpersonen*) oder Umformulierungen zum Einsatz.

Für die Lesbarkeit orientiert sich dieses Handbuch am **Hamburger
Verständlichkeitskonzept** nach Langer, Schulz von Thun und Tausch :cite:`langer2011`:

1. **Einfachheit:** Kurze, aktive Sätze (Richtwert rund 13 Wörter), Verbalstil statt
   Nominalstil, erklärte Fachbegriffe.
2. **Gliederung und Ordnung:** Aussagekräftige Titel (keine Einwort-Titel), klare
   Absätze nach Sinneinheiten, durchgehende Leserführung.
3. **Kürze und Prägnanz:** Konzentration auf das Wesentliche, Verzicht auf
   Füllwörter und unnötige Wiederholungen.
4. **Anregende Zusätze:** Gezielte Beispiele, Diagramme und Tabellen mit
   erläuterndem Begleittext :cite:`arnold2019`.

.. important::

   **Schweizer Hochdeutsch (de-CH):** Gemäss dem Leitfaden der Schweizerischen
   Bundeskanzlei :cite:`bk2018rechtschreibung` wird das deutsche Eszett (U+00DF,
   Scharf-s) in sämtlichen schweizerischen Hochschultexten konsequent durch
   Doppel-``ss`` ersetzt (z. B. *gross*, *Massnahme*, *Fliesskommazahl*, *sinngemäss*).
   Tausendertrennzeichen werden im Schweizer Zahlensatz mit Apostroph geschrieben
   (z. B. ``1'618``), sofern nicht internationale Normen etwas anderes verlangen.
