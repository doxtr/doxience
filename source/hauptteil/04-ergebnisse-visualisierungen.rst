.. _sec-ergebnisse:

Ergebnisse und Visualisierungen
===============================

Dieses Kapitel demonstriert praxisnahe, deterministisch reproduzierbare
Visualisierungen für sämtliche sechs Departemente der Hochschule Luzern. Alle
Python-basierten Grafiken werden durch ``scripts/generate_plots.py`` (``seed = 42``)
automatisch als Hell- und Dunkelvarianten erzeugt. Gemäss Eulenskript §3.3.2 wird
jede Darstellung im Text eingeführt, fachlich eingeordnet und — wo relevant — mit
einer Quellenangabe versehen :cite:`bendel2023,tufte2001`.

Wirtschaft
----------

In wirtschaftswissenschaftlichen Arbeiten dominieren Regressionsanalysen,
Kennzahlenvergleiche und Verteilungsdarstellungen. :numref:`fig-wirtschaft-reg`
zeigt eine OLS-Regression samt 95-%-Konfidenzband sowie die zugehörige
Residuendiagnose (``statsmodels``). Die gleichmässige Streuung der Residuen um null
bestätigt visuell die Annahme der Homoskedastizität.

.. _fig-wirtschaft-reg:

.. figure:: ../assets/plots/wirtschaft_regression.png
   :width: 96%

   OLS-Regression zum Zusammenhang zwischen Digitalisierungsindex und Umsatz je Vollzeitäquivalent (links) sowie Residuendiagnose (rechts)

.. hslu-source:: Eigene Simulation (seed = 42, n = 90) mit statsmodels.

Für den Vergleich mehrerer Kohorten oder Geschäftsbereiche eignen sich kombinierte
Violin- und Boxplots, weil sie neben Median und Quartilen auch die Dichteverteilung
offenlegen (:numref:`fig-wirtschaft-violin`).

.. _fig-wirtschaft-violin:

.. figure:: ../assets/plots/wirtschaft_verteilung.png
   :width: 82%

   Verteilung der Kohortengrössen nach Studienform (kombinierter Violin- und Boxplot)

.. hslu-source:: Synthetische Verteilung in Anlehnung an die Eckwerte in Bendel Larcher (2023, S. 19).
   :adapted:

Technik und Architektur
-----------------------

Ingenieur- und Architekturarbeiten kombinieren Messreihen mit Fehlerbalken,
Spektralanalysen, räumliche Kataster sowie skalierbare Vektordiagramme
:cite:`arnold2019,joerissen2014`. :numref:`fig-ta-fft` zeigt links eine gedämpfte
Trägerschwingung mit Messunsicherheit (±0,08 mm) und rechts das zugehörige
Welch-Leistungsdichtespektrum (``scipy.signal``), in dem die beiden Eigenfrequenzen
bei 6,5 Hz und 19,0 Hz klar hervortreten.

.. _fig-ta-fft:

.. figure:: ../assets/plots/ta_messreihe_fft.png
   :width: 96%

   Gedämpfte Trägerschwingung im Zeitbereich (links) und Spektralanalyse nach der Welch-Methode (rechts)

.. hslu-source:: Eigene Simulation (seed = 44, fs = 200 Hz) mit SciPy.

Für raumbezogene Fragestellungen — etwa Gebäudeenergie, Mobilität oder
Siedlungsentwicklung — erlaubt ``geopandas`` reproduzierbare Choroplethenkarten
(:numref:`fig-ta-karte`).

.. _fig-ta-karte:

.. figure:: ../assets/plots/ta_raum_energie.png
   :width: 82%

   Schematisches Energiekataster der Modellregion Zentralschweiz (Heizenergiebedarf in kWh/m²·a)

.. hslu-source:: Synthetische Polygongeometrie zur Illustration (2026).

Für exakte Vektorgrafiken im LaTeX-Satz (ohne Pixelartefakte im Druck) lässt sich
**TikZ / PGFPlots** direkt in reStructuredText einbetten (nachfolgende Abbildung):

.. tikz:: Exponentielle Abkühlungskurve (Newtonsches Gesetz) mit PGFPlots

   \begin{axis}[
     width=10cm, height=5.2cm,
     xlabel={Zeit $t$ (min)},
     ylabel={Temperaturdifferenz $\Delta T$ (K)},
     grid=major,
     legend pos=north east,
     domain=0:12, samples=60,
   ]
     \addplot[thick, hsluCurveA] {60*exp(-0.25*x)};
     \addlegendentry{Standarddämmung ($k=0.25$)}
     \addplot[thick, hsluCurveB, dashed] {60*exp(-0.12*x)};
     \addlegendentry{Minergie-P ($k=0.12$)}
   \end{axis}

Informatik
----------

In der Informatik stehen Evaluierungskurven maschinellen Lernens, asymptotische
Laufzeitvergleiche sowie formale Architektur- und Sequenzmodelle im Mittelpunkt.
:numref:`fig-inf-ml` vergleicht eine logistische Regression mit einem Random Forest
anhand von ROC-Kurven und Konfusionsmatrix (``scikit-learn``). Die ausgezogene und
die gestrichelte Linie sichern die Lesbarkeit auch im Graustufendruck.

.. _fig-inf-ml:

.. figure:: ../assets/plots/informatik_ml_eval.png
   :width: 96%

   ROC-Kurven im Klassifikationsvergleich (links) und Konfusionsmatrix des Random-Forest-Modells (rechts)

.. hslu-source:: Synthetischer Klassifikationsdatensatz (n = 600, seed = 42) mit scikit-learn.

Die empirische Einordnung von Algorithmen nutzt doppellogarithmische Diagramme, um
Wachstumsklassen wie :math:`O(n)`, :math:`O(n \log n)` und :math:`O(n^2)` als
Geraden bzw. konvexe Kurven trennscharf darzustellen (:numref:`fig-inf-komplex`).

.. _fig-inf-komplex:

.. figure:: ../assets/plots/informatik_komplexitaet.png
   :width: 82%

   Vergleich asymptotischer Laufzeitkomplexitäten in doppellogarithmischer Darstellung

.. hslu-source:: Eigene Berechnung (2026).

Zur Dokumentation von Software- und ML-Pipelines ergänzen **D2**
(:numref:`fig-inf-d2`), **PlantUML** und **Mermaid** den Quellcode:

.. _fig-inf-d2:

.. d2:: architektur_ml.d2
   :caption: Reproduzierbare ML-Auswertungspipeline (D2-Architekturdiagramm)
   :width: 92%

.. uml::
   :caption: Sequenzdiagramm eines API-gestützten Auswertungsaufrufs (PlantUML)

   @startuml
   skinparam shadowing false
   actor Studierende as U
   participant "CLI / doxtr" as CLI
   participant "Sphinx Builder" as S
   database "BibTeX & CSV" as DB
   U -> CLI : doxtr build --verify
   CLI -> S : Starte HTML/EPUB/PDF
   S -> DB : Lade Quellen & Tabellen
   DB --> S : Validierte Daten
   S --> CLI : Artefakte & Prüfsummen
   CLI --> U : Build erfolgreich
   @enduml

Soziale Arbeit
--------------

Befragungen und Netzwerkanalysen bilden zentrale Werkzeuge in der Sozialen Arbeit
:cite:`mayring1999,friedrichs1990`. :numref:`fig-sa-likert` stellt die Ergebnisse
einer fünfstufigen Likert-Befragung (``n = 180``) als divergierendes Balkendiagramm
dar, zentriert auf den neutralen Mittelpunkt. Diese Darstellung vermeidet visuelle
Verzerrungen zugunsten positiver oder negativer Antworten.

.. _fig-sa-likert:

.. figure:: ../assets/plots/soziale_arbeit_likert.png
   :width: 92%

   Divergierendes Likert-Diagramm zur Bewertung sozialer Beratungsangebote (n = 180)

.. hslu-source:: Synthetische Befragungsdaten zur Illustration (2026).

Qualitative und strukturelle Beziehungen zwischen Akteurinnen, Akteuren und
Fachstellen lassen sich mit ``networkx`` als gewichtetes Netzwerk darstellen
(:numref:`fig-sa-netz`). Die Knotengrösse kodiert die Betweenness-Zentralität und
hebt die Koordinationsfunktion der Beratungsstelle unmittelbar hervor.

.. _fig-sa-netz:

.. figure:: ../assets/plots/soziale_arbeit_netzwerk.png
   :width: 82%

   Akteurs- und Unterstützungsnetzwerk mit Betweenness-Zentralität (NetworkX)

.. hslu-source:: Eigene Modellierung (seed = 42, 2026).

Design Film Kunst
-----------------

In gestalterischen und kunstnahen Disziplinen müssen visuelle Entscheidungen
argumentativ und empirisch nachvollziehbar belegt werden :cite:`kress2006`.
:numref:`fig-dfk-kontrast` nutzt **Plotly / Kaleido**, um die exakt berechneten
WCAG-Kontrastverhältnisse aller sechs HSLU-Departementsakzente im Hell- und
Dunkelmodus gegen die Schwellenwerte AA (4,5:1) und AAA (7,0:1) auszuwerten.

.. _fig-dfk-kontrast:

.. figure:: ../assets/plots/dfk_farb_kontrast.png
   :width: 92%

   Exakte WCAG-Kontrastverhältnisse der sechs HSLU-Departementsakzente (Hell- und Dunkelmodus)

.. hslu-source:: Berechnet aus den Palettendefinitionen von doxtr-theme-hslu (2026).

Musik
-----

Musikwissenschaftliche Arbeiten kombinieren nach dem Leitfaden *«Zitieren mit
Stil!»* :cite:`hslumus2023` akustische Analysen mit Noten- oder Harmoniebeispielen.
:numref:`fig-mus-spektrum` visualisiert das Obertonspektrum und Auskling-Spektrogramm
des Kammertons a¹ (:math:`f_0 = 440\,\text{Hz}`) mit seinen ersten fünf Teiltönen.

.. _fig-mus-spektrum:

.. figure:: ../assets/plots/musik_akustik_spektrum.png
   :width: 96%

   Obertonspektrum (links) und Auskling-Spektrogramm (rechts) des Kammertons a¹ (440 Hz)

.. hslu-source:: Synthetisches Sinussummen-Signal (fs = 8 kHz) mit SciPy.

Zur prägnanten Notation von Akkordfolgen im Fliesstext unterstützt ``doxtr-music``
strukturiertes Harmonie-Markup direkt in reStructuredText:

.. chord-progression::
   :key: C

   C | Am | F | G7
   Dm | G7 | C | C
