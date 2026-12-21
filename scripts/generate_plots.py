#!/usr/bin/env python3
"""Deterministic generator for paired light & _dark scientific plots across all 6 HSLU departments.

Uses matplotlib, seaborn, scipy, statsmodels, scikit-learn, networkx, geopandas, plotly+kaleido,
numpy, and pandas (seed=42) to produce 300 DPI publication-ready figures in source/assets/plots/.
"""

from __future__ import annotations

import os
from pathlib import Path

# Reuse Reactor's pre-provisioned Puppeteer Chromium for Kaleido v1
if not os.environ.get("BROWSER_PATH"):
    _candidates = sorted(
        Path("/root/.cache/puppeteer/chrome").glob("**/chrome"),
        reverse=True,
    )
    for _c in _candidates:
        if _c.is_file() and os.access(_c, os.X_OK):
            os.environ["BROWSER_PATH"] = str(_c)
            break

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import seaborn as sns
import statsmodels.api as sm
from scipy import signal
from shapely.geometry import Polygon
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import auc, confusion_matrix, roc_curve
from sklearn.model_selection import train_test_split

OUT_DIR = Path(__file__).resolve().parent.parent / "source" / "assets" / "plots"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def _palette(dark: bool) -> dict[str, str]:
    if dark:
        return {
            "bg": "#0F141C",
            "panel": "#171E29",
            "fg": "#EDF0F5",
            "muted": "#A4B0C2",
            "grid": "#323F54",
            "w": "#6DB3F2",
            "ta": "#FF8092",
            "inf": "#5CD6AB",
            "sa": "#DE92CC",
            "dfk": "#FB9C4F",
            "mus": "#C4B5FD",
            "neutral": "#94A3B8",
        }
    return {
        "bg": "#FFFFFF",
        "panel": "#F4F5F7",
        "fg": "#14181F",
        "muted": "#4E5664",
        "grid": "#CBD5E1",
        "w": "#00508C",
        "ta": "#B5122B",
        "inf": "#0B6E4F",
        "sa": "#7A2866",
        "dfk": "#9A3412",
        "mus": "#5B21B6",
        "neutral": "#475569",
    }


def _apply_rc(p: dict[str, str]) -> None:
    plt.rcParams.update(
        {
            "font.family": "Liberation Sans",
            "font.size": 10,
            "axes.facecolor": p["bg"],
            "figure.facecolor": p["bg"],
            "axes.edgecolor": p["muted"],
            "axes.labelcolor": p["fg"],
            "text.color": p["fg"],
            "xtick.color": p["muted"],
            "ytick.color": p["muted"],
            "grid.color": p["grid"],
            "grid.linestyle": "--",
            "grid.linewidth": 0.6,
            "legend.facecolor": p["panel"],
            "legend.edgecolor": p["grid"],
            "savefig.facecolor": p["bg"],
            "savefig.edgecolor": p["bg"],
        }
    )


def _save(fig: plt.Figure, stem: str, dark: bool) -> None:
    suffix = "_dark" if dark else ""
    out = OUT_DIR / f"{stem}{suffix}.png"
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)


# 1a. Wirtschaft: OLS regression + 95% CI + residuals
def plot_wirtschaft_regression(dark: bool) -> None:
    rng = np.random.default_rng(42)
    p = _palette(dark)
    _apply_rc(p)

    x = np.linspace(1.0, 20.0, 90)
    y = 42.0 + 3.4 * x + rng.normal(0, 6.2, size=len(x))
    X = sm.add_constant(x)
    model = sm.OLS(y, X).fit()
    pred = model.get_prediction(X).summary_frame(alpha=0.05)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))
    ax1.scatter(x, y, s=20, alpha=0.72, color=p["w"], label="Beobachtungen (n = 90)")
    ax1.plot(x, pred["mean"], color=p["ta"], linewidth=2.0, linestyle="-", label=f"OLS (R² = {model.rsquared:.2f})")
    ax1.fill_between(x, pred["mean_ci_lower"], pred["mean_ci_upper"], color=p["ta"], alpha=0.18, label="95-%-Konfidenzband")
    ax1.set_title("OLS-Regression: Digitalisierungsgrad vs. Produktivität", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Digitalisierungsindex (Punkte)")
    ax1.set_ylabel("Umsatz je VZÄ (TCHF)")
    ax1.grid(True)
    ax1.legend(loc="upper left", fontsize=8)

    ax2.axhline(0, color=p["muted"], linewidth=1.0, linestyle="-")
    ax2.scatter(pred["mean"], model.resid, s=20, color=p["inf"], alpha=0.8, label="Residuen")
    ax2.set_title("Residuendiagnose (Homoskedastizität)", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Geschätzter Wert (TCHF)")
    ax2.set_ylabel("Residuum (TCHF)")
    ax2.grid(True)
    ax2.legend(loc="upper right", fontsize=8)

    fig.tight_layout()
    _save(fig, "wirtschaft_regression", dark)


# 1b. Wirtschaft: Violin + boxplot distribution (B&W-safe line styles & markers)
def plot_wirtschaft_verteilung(dark: bool) -> None:
    rng = np.random.default_rng(43)
    p = _palette(dark)
    _apply_rc(p)

    groups = ["Bachelor", "Master", "MAS", "CAS/DAS"]
    means = [1505, 451, 941, 1527]
    stds = [120, 65, 95, 140]
    rows = []
    for g, m, s in zip(groups, means, stds):
        vals = rng.normal(m, s, size=80)
        for v in vals:
            rows.append({"Lehrgang": g, "Studierende": v})
    df = pd.DataFrame(rows)

    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    sns.violinplot(data=df, x="Lehrgang", y="Studierende", hue="Lehrgang", palette=[p["w"], p["ta"], p["inf"], p["dfk"]], inner="box", linewidth=1.1, legend=False, ax=ax)
    ax.set_title("Synthetische Verteilung der Kohortengrössen nach Studienform", fontsize=10.5, fontweight="bold")
    ax.set_xlabel("Studienform (HSLU Wirtschaft)")
    ax.set_ylabel("Anzahl Studierende (Personen)")
    ax.grid(True, axis="y")
    fig.tight_layout()
    _save(fig, "wirtschaft_verteilung", dark)


# 2a. Technik & Architektur: Damped oscillation + FFT frequency spectrum
def plot_ta_messreihe_fft(dark: bool) -> None:
    rng = np.random.default_rng(44)
    p = _palette(dark)
    _apply_rc(p)

    fs = 200.0
    t = np.linspace(0, 2.0, int(fs * 2), endpoint=False)
    sig_clean = np.exp(-1.2 * t) * (1.0 * np.sin(2 * np.pi * 6.5 * t) + 0.45 * np.sin(2 * np.pi * 19.0 * t))
    sig_meas = sig_clean + rng.normal(0, 0.08, size=t.size)
    freqs, psd = signal.welch(sig_meas, fs=fs, nperseg=256)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))
    step = 10
    ax1.plot(t, sig_clean, color=p["ta"], linewidth=1.6, linestyle="-", label="Modellkurve")
    ax1.errorbar(t[::step], sig_meas[::step], yerr=0.08, fmt="o", markersize=2.8, color=p["w"], alpha=0.85, elinewidth=0.7, label="Messwerte (±0,08 mm)")
    ax1.set_title("Gedämpfte Trägerschwingung (Zeitbereich)", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Zeit t (s)")
    ax1.set_ylabel("Auslenkung x (mm)")
    ax1.grid(True)
    ax1.legend(loc="upper right", fontsize=8)

    ax2.plot(freqs, psd, color=p["ta"], linewidth=1.8, linestyle="-", label="Leistungsdichte (Welch)")
    ax2.axvline(6.5, color=p["w"], linestyle="--", linewidth=1.2, label="Eigenfrequenz f₁ = 6,5 Hz")
    ax2.axvline(19.0, color=p["inf"], linestyle=":", linewidth=1.4, label="Eigenfrequenz f₂ = 19,0 Hz")
    ax2.set_xlim(0, 40)
    ax2.set_title("Spektralanalyse mittels FFT / Welch-Methode", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Frequenz f (Hz)")
    ax2.set_ylabel("PSD (mm²/Hz)")
    ax2.grid(True)
    ax2.legend(loc="upper right", fontsize=8)

    fig.tight_layout()
    _save(fig, "ta_messreihe_fft", dark)


# 2b. Technik & Architektur: GeoPandas synthetic Zentralschweiz energy choropleth
def plot_ta_raum_energie(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    # Schematic synthetic polygons representing 6 Zentralschweiz districts
    polys = [
        ("Luzern Stadt", Polygon([(0, 1), (1.3, 1.1), (1.4, 2.2), (0.1, 2.1)]), 62),
        ("Emmen–Rotkreuz", Polygon([(1.3, 1.1), (2.7, 1.0), (2.8, 2.1), (1.4, 2.2)]), 78),
        ("Entlebuch", Polygon([(-1.2, 0.0), (0.1, 0.1), (0.1, 2.1), (-1.1, 1.8)]), 41),
        ("Zug–Baar", Polygon([(2.7, 1.0), (4.0, 1.2), (3.8, 2.3), (2.8, 2.1)]), 85),
        ("Schwyz", Polygon([(2.7, 0.0), (4.2, 0.0), (4.0, 1.2), (2.7, 1.0)]), 54),
        ("Ob-/Nidwalden", Polygon([(0.1, 0.1), (2.7, 0.0), (2.7, 1.0), (1.3, 1.1), (0.1, 0.9)]), 48),
    ]
    gdf = gpd.GeoDataFrame(
        {"Zone": [x[0] for x in polys], "Kennwert": [x[2] for x in polys]},
        geometry=[x[1] for x in polys],
    )
    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    cmap = "magma" if dark else "YlOrRd"
    gdf.plot(column="Kennwert", cmap=cmap, edgecolor=p["bg"], linewidth=1.6, legend=True, ax=ax, legend_kwds={"label": "Heizenergiebedarf (kWh/m²·a)"})
    for idx, row in gdf.iterrows():
        c = row.geometry.centroid
        txt_col = "#FFFFFF" if (dark and row["Kennwert"] < 70) or (not dark and row["Kennwert"] >= 70) else "#14181F"
        ax.text(c.x, c.y, f"{row['Zone']}\n{row['Kennwert']}", ha="center", va="center", fontsize=8, fontweight="bold", color=txt_col)
    ax.set_title("Schematisches Energiekataster Modellregion Zentralschweiz", fontsize=10.5, fontweight="bold")
    ax.set_axis_off()
    fig.tight_layout()
    _save(fig, "ta_raum_energie", dark)


# 3a. Informatik: ROC/AUC curves + Confusion matrix
def plot_informatik_ml_eval(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    X, y = make_classification(
        n_samples=600, n_features=12, n_informative=6, n_redundant=2, random_state=42, class_sep=1.2
    )
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.35, random_state=42)
    lr = LogisticRegression(random_state=42).fit(X_tr, y_tr)
    rf = RandomForestClassifier(n_estimators=80, random_state=42).fit(X_tr, y_tr)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))
    for name, clf, color, ls in [
        ("Logistische Regression", lr, p["w"], "--"),
        ("Random Forest (80 Bäume)", rf, p["inf"], "-"),
    ]:
        probs = clf.predict_proba(X_te)[:, 1]
        fpr, tpr, _ = roc_curve(y_te, probs)
        score = auc(fpr, tpr)
        ax1.plot(fpr, tpr, color=color, linestyle=ls, linewidth=2.0, label=f"{name} (AUC = {score:.3f})")
    ax1.plot([0, 1], [0, 1], color=p["muted"], linestyle=":", linewidth=1.1, label="Zufall (AUC = 0.500)")
    ax1.set_title("ROC-Kurven im Modellvergleich", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Falsch-Positiv-Rate (FPR)")
    ax1.set_ylabel("Richtig-Positiv-Rate (TPR)")
    ax1.grid(True)
    ax1.legend(loc="lower right", fontsize=8)

    cm = confusion_matrix(y_te, rf.predict(X_te))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues" if not dark else "viridis",
        cbar=False,
        xticklabels=["Negativ", "Positiv"],
        yticklabels=["Negativ", "Positiv"],
        ax=ax2,
    )
    ax2.set_title("Konfusionsmatrix (Random Forest, n = 210)", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Vorhergesagte Klasse")
    ax2.set_ylabel("Tatsächliche Klasse")

    fig.tight_layout()
    _save(fig, "informatik_ml_eval", dark)


# 3b. Informatik: Empirical runtime complexity curves
def plot_informatik_komplexitaet(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    n = np.logspace(1, 3.3, 40)
    t_lin = 0.008 * n
    t_nlogn = 0.004 * n * np.log2(n)
    t_quad = 0.00018 * (n**2)

    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    ax.loglog(n, t_lin, color=p["inf"], linestyle="-", linewidth=2.0, marker="o", markevery=6, markersize=4, label="O(n) – Lineare Suche")
    ax.loglog(n, t_nlogn, color=p["w"], linestyle="--", linewidth=2.0, marker="s", markevery=6, markersize=4, label="O(n log n) – Mergesort")
    ax.loglog(n, t_quad, color=p["ta"], linestyle=":", linewidth=2.2, marker="^", markevery=6, markersize=4.5, label="O(n²) – Insertion-Sort")
    ax.set_title("Asymptotisches Laufzeitverhalten (Log-Log-Skala)", fontsize=10.5, fontweight="bold")
    ax.set_xlabel("Eingabegrösse n (Elemente)")
    ax.set_ylabel("Normierte Rechenzeit (ms)")
    ax.grid(True, which="both")
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout()
    _save(fig, "informatik_komplexitaet", dark)


# 4a. Soziale Arbeit: Diverging Likert chart
def plot_soziale_arbeit_likert(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    items = [
        "Klare Zielvereinbarung",
        "Erreichbarkeit Fachstelle",
        "Partizipation im Prozess",
        "Transparenz Datenschutz",
        "Nachhaltigkeit Massnahmen",
    ]
    # Percentages summing to 100 per row: [strongly disagree, disagree, neutral, agree, strongly agree]
    data = np.array([
        [4, 8, 12, 42, 34],
        [6, 12, 18, 38, 26],
        [3, 9, 14, 40, 34],
        [5, 7, 15, 36, 37],
        [8, 14, 21, 35, 22],
    ])
    labels = ["Trifft gar nicht zu", "Trifft eher nicht zu", "Neutral", "Trifft eher zu", "Trifft voll zu"]
    colors = [p["ta"], p["dfk"], p["neutral"], p["w"], p["inf"]]

    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    y = np.arange(len(items))
    # Center around neutral midpoint
    left_offset = data[:, 0] + data[:, 1] + data[:, 2] / 2.0
    starts = -left_offset
    bar_txt_color = "#0F141C" if dark else "#FFFFFF"
    for col_idx in range(5):
        widths = data[:, col_idx]
        ax.barh(y, widths, left=starts, color=colors[col_idx], edgecolor=p["bg"], height=0.62, label=labels[col_idx])
        for row_idx, w_val in enumerate(widths):
            if w_val >= 8:
                ax.text(starts[row_idx] + w_val / 2, row_idx, f"{w_val}%", va="center", ha="center", fontsize=7.5, color=bar_txt_color, fontweight="bold")
        starts = starts + widths

    ax.axvline(0, color=p["fg"], linewidth=1.0)
    ax.set_yticks(y)
    ax.set_yticklabels(items)
    ax.set_xlabel("Abweichung vom neutralen Mittelpunkt (% der Befragten, n = 180)")
    ax.set_title("Bewertung sozialer Beratungsangebote (Likert-Skala)", fontsize=10.5, fontweight="bold")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=5, fontsize=7.8)
    ax.grid(True, axis="x")
    fig.tight_layout()
    _save(fig, "soziale_arbeit_likert", dark)


# 4b. Soziale Arbeit: NetworkX actor support graph
def plot_soziale_arbeit_netzwerk(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    G = nx.Graph()
    edges = [
        ("Klient/in", "Beratung", 3), ("Klient/in", "Familie", 2), ("Klient/in", "Arbeit", 1),
        ("Beratung", "Sozialamt", 3), ("Beratung", "KESB", 2), ("Beratung", "Schule", 2),
        ("Beratung", "Gesundheit", 2), ("Familie", "Schule", 1), ("Sozialamt", "Arbeit", 2),
        ("Gesundheit", "Therapie", 3), ("Beratung", "Therapie", 2), ("Arbeit", "Coaching", 2),
        ("Coaching", "Beratung", 1),
    ]
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
    bc = nx.betweenness_centrality(G)
    pos = nx.spring_layout(G, seed=42, k=1.25)

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    sizes = [600 + 2600 * bc[n] for n in G.nodes()]
    node_colors = [p["sa"] if n == "Beratung" else (p["w"] if n == "Klient/in" else p["inf"]) for n in G.nodes()]
    widths = [G[u][v]["weight"] * 0.9 for u, v in G.edges()]

    nx.draw_networkx_edges(G, pos, width=widths, edge_color=p["muted"], alpha=0.75, ax=ax)
    nx.draw_networkx_nodes(G, pos, node_size=sizes, node_color=node_colors, edgecolors=p["bg"], linewidths=1.5, ax=ax)
    nx.draw_networkx_labels(G, pos, font_family="Liberation Sans", font_size=8.2, font_color=p["fg"], font_weight="bold", bbox={"facecolor": p["panel"], "edgecolor": "none", "alpha": 0.78, "pad": 1.2}, ax=ax)
    ax.set_title("Akteurs- und Unterstützungsnetzwerk (Knotengrösse = Betweenness-Zentralität)", fontsize=10.2, fontweight="bold")
    ax.set_axis_off()
    fig.tight_layout()
    _save(fig, "soziale_arbeit_netzwerk", dark)


# 5. Design Film Kunst: Plotly + Kaleido WCAG luminance & contrast spectrum
def plot_dfk_farb_kontrast(dark: bool) -> None:
    from doxtr_theme_core import get_contrast_ratio
    from doxtr_theme_hslu.profiles import HSLU_PROFILES

    p = _palette(dark)
    keys = [
        "wirtschaft",
        "technik-architektur",
        "informatik",
        "soziale-arbeit",
        "design-film-kunst",
        "musik",
    ]
    depts = ["Wirtschaft", "T&A", "Informatik", "Soz. Arbeit", "Design/Kunst", "Musik"]
    light_cr = [round(get_contrast_ratio(HSLU_PROFILES[k].dept_accent_light, "#FFFFFF"), 2) for k in keys]
    dark_cr = [round(get_contrast_ratio(HSLU_PROFILES[k].dept_accent_dark, "#0F141C"), 2) for k in keys]

    fig = go.Figure()
    fig.add_trace(go.Bar(name="Hellmodus (vs. #FFFFFF)", x=depts, y=light_cr, marker_color=p["dfk"]))
    fig.add_trace(go.Bar(name="Dunkelmodus (vs. #0F141C)", x=depts, y=dark_cr, marker_color=p["w"]))
    fig.add_hline(
        y=4.5,
        line_dash="dash",
        line_color=p["ta"],
        annotation_text="WCAG AA (4.5:1)",
        annotation_position="top left",
        annotation_bgcolor=p["bg"],
        annotation_bordercolor=p["ta"],
        annotation_borderwidth=1,
        annotation_borderpad=3,
        annotation_font_color=p["fg"],
    )
    fig.add_hline(
        y=7.0,
        line_dash="dot",
        line_color=p["inf"],
        annotation_text="WCAG AAA (7.0:1)",
        annotation_position="top right",
        annotation_bgcolor=p["bg"],
        annotation_bordercolor=p["inf"],
        annotation_borderwidth=1,
        annotation_borderpad=3,
        annotation_font_color=p["fg"],
    )
    fig.update_layout(
        title="WCAG-Kontrastverhältnisse der sechs HSLU-Departementsakzente",
        yaxis_title="Kontrastverhältnis (:1)",
        barmode="group",
        font={"family": "Liberation Sans", "color": p["fg"], "size": 12},
        paper_bgcolor=p["bg"],
        plot_bgcolor=p["panel"],
        legend={"orientation": "h", "yanchor": "bottom", "y": -0.24, "x": 0.15},
        margin={"l": 60, "r": 30, "t": 60, "b": 70},
        width=960,
        height=440,
    )
    fig.update_xaxes(gridcolor=p["grid"])
    fig.update_yaxes(gridcolor=p["grid"], range=[0, 12])
    suffix = "_dark" if dark else ""
    fig.write_image(str(OUT_DIR / f"dfk_farb_kontrast{suffix}.png"), scale=2)


# 6. Musik: Acoustic harmonic overtone spectrum & spectrogram of A4 = 440 Hz
def plot_musik_akustik_spektrum(dark: bool) -> None:
    p = _palette(dark)
    _apply_rc(p)

    sr = 8000
    dur = 1.0
    t = np.linspace(0, dur, int(sr * dur), endpoint=False)
    f0 = 440.0
    harmonics = [(1, 1.0, 1.5), (2, 0.55, 2.2), (3, 0.32, 3.0), (4, 0.18, 4.0), (5, 0.10, 5.2)]
    audio = sum(amp * np.exp(-dec * t) * np.sin(2 * np.pi * k * f0 * t) for k, amp, dec in harmonics)

    freqs = np.fft.rfftfreq(len(audio), 1.0 / sr)
    mag_db = 20 * np.log10(np.abs(np.fft.rfft(audio)) / (len(audio) / 2) + 1e-6)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))
    ax1.plot(freqs, mag_db, color=p["mus"], linewidth=1.4, label="FFT-Spektrum (Kammerton a¹)")
    for k, _, _ in harmonics:
        ax1.axvline(k * f0, color=p["muted"], linestyle=":", linewidth=0.7)
    ax1.set_xlim(200, 2600)
    ax1.set_ylim(-65, 5)
    ax1.set_title("Obertonspektrum von a¹ (f₀ = 440 Hz)", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Frequenz (Hz)")
    ax1.set_ylabel("Pegel (dB)")
    ax1.grid(True)
    ax1.legend(loc="upper right", fontsize=8)

    f_sp, t_sp, Sxx = signal.spectrogram(audio, sr, nperseg=512, noverlap=384)
    im = ax2.pcolormesh(t_sp, f_sp, 10 * np.log10(Sxx + 1e-10), shading="gouraud", cmap="magma" if dark else "PuBuGn")
    ax2.set_ylim(200, 2600)
    ax2.set_title("Auskling-Spektrogramm (Teiltonzerfall)", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Zeit t (s)")
    ax2.set_ylabel("Frequenz (Hz)")
    fig.colorbar(im, ax=ax2, label="Leistung (dB)")

    fig.tight_layout()
    _save(fig, "musik_akustik_spektrum", dark)


def main() -> None:
    generators = [
        plot_wirtschaft_regression,
        plot_wirtschaft_verteilung,
        plot_ta_messreihe_fft,
        plot_ta_raum_energie,
        plot_informatik_ml_eval,
        plot_informatik_komplexitaet,
        plot_soziale_arbeit_likert,
        plot_soziale_arbeit_netzwerk,
        plot_dfk_farb_kontrast,
        plot_musik_akustik_spektrum,
    ]
    for fn in generators:
        for dark in (False, True):
            fn(dark)
    created = sorted(p.name for p in OUT_DIR.glob("*.png"))
    print(f"Generated {len(created)} plots in {OUT_DIR}:")
    for name in created:
        print(" -", name)


if __name__ == "__main__":
    main()
