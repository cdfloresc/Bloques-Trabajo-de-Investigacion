"""
B6_generar_figuras.py
Genera B6_fig1.png (comparación IoU ± IC 95%) y B6_fig2.png (distribución de datos).
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch

plt.rcParams.update({
    "font.family": "serif", "font.size": 10, "axes.titlesize": 12,
    "axes.labelsize": 11, "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 9,
})

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARTICULO_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "Articulo"))
EVAL_PATH = os.path.join(ARTICULO_DIR, "results", "evaluation_metrics_summary.json")
TIDY_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "Bloque 5", "B5_datos_procesados.csv"))


def generar_fig1():
    with open(EVAL_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    n_test = data["dataset_counts"]["test_patches"]
    m_by = data["metrics_by_model"]
    order = [
        ("Baseline_NDBI_BSI", "NDBI / BSI\n(Umbral)", "#7f8c8d"),
        ("SegFormer_E1_RGB", "SegFormer E1\n(RGB 3 ch)", "#e67e22"),
        ("SegFormer_E2_Multispectral", "SegFormer E2\n(Multi 5 ch)", "#d35400"),
        ("SegFormer_E3_Multimodal_DEM", "SegFormer E3\n(+DEM 6 ch)", "#a04000"),
        ("UNet_E1_RGB", "U-Net E1\n(RGB 3 ch)", "#3498db"),
        ("UNet_E2_Multispectral", "U-Net E2\n(Multi 5 ch)", "#2980b9"),
        ("UNet_E3_Multimodal_DEM", "U-Net E3\n(+DEM 6 ch)", "#1b4f72"),
    ]

    labels, means, ci95, colors = [], [], [], []
    for key, lbl, col in order:
        info = m_by[key]
        mu, sd = float(info["Mean_Patch_IoU"]), float(info["Std_Patch_IoU"])
        labels.append(lbl)
        means.append(mu)
        ci95.append(1.96 * (sd / np.sqrt(n_test)))
        colors.append(col)

    fig, ax = plt.subplots(figsize=(10, 5.4), dpi=300)
    x = np.arange(len(labels))
    bars = ax.bar(x, means, yerr=ci95, capsize=5, color=colors, edgecolor="black", linewidth=0.7, alpha=0.9)
    for bar, mu, err in zip(bars, means, ci95):
        ax.text(bar.get_x() + bar.get_width() / 2.0, mu + err + 1.5, f"{mu:.2f}%\n(±{err:.2f})",
                ha="center", va="bottom", fontsize=8.5, fontweight="bold")

    ax.legend(handles=[
        Patch(facecolor="#7f8c8d", edgecolor="black", label="Referencia espectral (NDBI/BSI)"),
        Patch(facecolor="#d35400", edgecolor="black", label="SegFormer (MiT-B0)"),
        Patch(facecolor="#2980b9", edgecolor="black", label="U-Net (ResNet-34)"),
    ], loc="upper left", frameon=True, title="Familia de modelo")

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("IoU promedio por parche (%) [IC 95 %]")
    ax.set_xlabel("Configuración experimental (tratamiento de entrada y arquitectura)")
    ax.set_ylim(0, 108)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_title("Comparación de desempeño (IoU ± IC 95 %) en prueba independiente (n = 195 parches)", pad=12, fontweight="bold")
    fig.text(0.01, 0.01, "Fuente: Articulo/results/evaluation_metrics_summary.json | Script: Bloque 6/B6_generar_figuras.py", fontsize=8, color="#444444")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(os.path.join(BASE_DIR, "B6_fig1.png"), dpi=300)
    plt.close(fig)


def generar_fig2():
    df = pd.read_csv(TIDY_PATH)
    df["built_pct"] = df["built_ratio"] * 100.0
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), dpi=300)
    palette = {"train": "#2e86c1", "val": "#f39c12", "test": "#27ae60"}
    order = ["train", "val", "test"]

    sns.boxplot(data=df, x="split", y="built_pct", hue="split", order=order, palette=palette, ax=axes[0], legend=False, width=0.55)
    axes[0].set_title("Área construida por parche", fontweight="bold")
    axes[0].set_xlabel("Partición espacial (Split)")
    axes[0].set_ylabel("Proporción construida (%)")
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)

    sns.histplot(data=df, x="mean_slope_deg", hue="split", hue_order=order, palette=palette, kde=True, element="step", stat="density", common_norm=False, ax=axes[1])
    axes[1].set_title("Pendiente media por partición", fontweight="bold")
    axes[1].set_xlabel("Pendiente topográfica media (°)")
    axes[1].set_ylabel("Densidad de probabilidad")
    axes[1].grid(axis="y", linestyle="--", alpha=0.4)

    fig.suptitle("Distribución de cobertura construida y pendiente en 1 144 parches (12 sectores)", fontsize=12.5, fontweight="bold", y=0.98)
    fig.text(0.01, 0.01, "Fuente: Bloque 5/B5_datos_procesados.csv | Script: Bloque 6/B6_generar_figuras.py", fontsize=8, color="#444444")
    plt.tight_layout(rect=[0, 0.04, 1, 0.94])
    fig.savefig(os.path.join(BASE_DIR, "B6_fig2.png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    generar_fig1()
    generar_fig2()
    print("[+] Bloque 6 completado.")
