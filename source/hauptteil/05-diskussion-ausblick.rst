.. _sec-diskussion:

Diskussion und Ausblick
=======================

Kritische Reflexion von Methodik und Ergebnissen
------------------------------------------------

Die exemplarische Umsetzung belegt, dass beide Ausgangsfragen (F1 und F2) bejaht
werden können. Durch die konsequente Trennung von Inhalt (reStructuredText, CSV,
BibTeX) und Gestaltung (``doxtr-theme-hslu`` sowie drei Format-Layout-Engines) lassen
sich sämtliche sechs Departementsvorgaben — von ``twoside``/``oneside`` über
Kopfzeilen und Zitierstile bis zur Position von Abbildungslegenden — über einen
einzigen Konfigurationsschalter steuern (**H1 gestützt**).

Gleichzeitig offenbaren sich drei praxisrelevante Grenzen:

- **Formale Sonderwünsche von Dozierenden:** Einzelne Module weichen bei
  Seitenrändern, Deckblatt-Angaben oder Zitierregeln punktuell vom
  Departementsstandard ab. Die granularen ``hslu_*``-Schalter federn solche Fälle
  gezielt ab.
- **Druckbild vs. Bildschirm:** Komplexe Vektor- oder Farbgrafiken verlangen im
  Schwarz-Weiss-Druck zusätzliche Kodierung über Linienstile, Schraffuren und
  Markierungssymbole (**H2 gestützt**).
- **Reproduzierbarkeit von Primärdaten:** Während synthetische Beispielskripte
  deterministisch laufen (``seed = 42``), erfordern reale Umfragen und
  Labormessungen eine saubere Anonymisierung gemäss DSG :cite:`dsg2020`.

Konsolidierte Prüfchecklisten
-----------------------------

:numref:`tab-checkliste` fasst die zentralen Prüfpunkte aus dem Eulenskript 2023
:cite:`bendel2023` sowie den drei Checklisten des T&A-Leitfadens :cite:`arnold2019`
für die Schlussredaktion zusammen.

.. _tab-checkliste:

.. list-table:: Konsolidierte Schlussredaktions-Checkliste (Eulenskript & T&A)
   :header-rows: 1
   :widths: 22 60 18

   * - Prüfbereich
     - Konkretes Kriterium
     - Status
   * - Aufbau & Gliederung
     - Deckblatt, Titelblatt, Zusammenfassung, Inhaltsverzeichnis, Hauptteil (1..N), Literatur, Anhang, Erklärung
     - Geprüft
   * - Nummerierung
     - Nur Hauptteil dezimal (max. 4 Stufen); keine Einzel-Unterkapitel (z. B. 3.1 ohne 3.2)
     - Geprüft
   * - Zitate & Quellen
     - Alle wörtlichen und sinngemässen Zitate belegt; Literaturverzeichnis alphabetisch & einheitlich
     - Geprüft
   * - Illustrationen
     - ``Abb.``/``Tab.`` fortlaufend nummeriert, im Text kommentiert, Quellen & Dimensionen angegeben
     - Geprüft
   * - Sprache & Schweiz
     - Neutrale Wissenschaftssprache, gendergerecht, konsequentes ``ss`` (kein Eszett), klare Sätze
     - Geprüft
   * - Gestaltung & Abgabe
     - Konsistente Ränder, Zeilenabstand 1.3–1.4, Logo-Entscheid dokumentiert, PDF/EPUB validiert
     - Geprüft

.. hslu-source:: Eigene Synthese nach Bendel Larcher (2023, S. 22–24) und Arnold et al. (2019, S. 112–114).
   :adapted:

Ausblick auf reproduzierbares Publizieren und KI-Transparenz
------------------------------------------------------------

Die Weiterentwicklung wissenschaftlicher Arbeitsabläufe wird stark durch **Open
Science**, ausführbare Notebooks und transparente **KI-Deklarationen** geprägt.
Künftige Versionen von ``doxtr-theme-hslu`` können auf diesem Fundament aufbauen,
indem automatisierte Prüfregeln (etwa für Bildauflösung, WCAG-Kontrast, Helvetismen
oder Zitationsabgleich) direkt in CI/CD-Pipelines ausgeführt werden. Damit wird
wissenschaftliche Sorgfalt nicht erst am Abend vor der Abgabe geprüft, sondern
kontinuierlich im gesamten Schreibprozess abgesichert.
