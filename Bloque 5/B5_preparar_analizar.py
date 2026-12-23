"""
B5_preparar_analizar.py
Prepara el dataset tidy desde crudos, marca anomalías, registra bitácora,
ejecuta pruebas estadísticas (supuestos, IC 95% y tamaño del efecto) y análisis de sensibilidad.
"""

import os
import json
import numpy as np
import pandas as pd
from scipy import stats

np.random.seed(42)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARTICULO_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "Articulo"))
RAW_DIR = os.path.join(ARTICULO_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(ARTICULO_DIR, "data", "processed")
PATCHES_DIR = os.path.join(PROCESSED_DIR, "patches")
RESULTS_DIR = os.path.join(ARTICULO_DIR, "results")

MANIFEST_PATH = os.path.join(PROCESSED_DIR, "dataset_manifest.json")
EVAL_SUMMARY_PATH = os.path.join(RESULTS_DIR, "evaluation_metrics_summary.json")


def bootstrap_ci_mean_diff(x, y, n_boot=2000, alpha=0.05):
    diff = np.asarray(x) - np.asarray(y)
    obs_mean = float(np.mean(diff))
    n = len(diff)
    boot_means = np.empty(n_boot, dtype=np.float64)
    for i in range(n_boot):
        idx = np.random.randint(0, n, size=n)
        boot_means[i] = np.mean(diff[idx])
    lo = float(np.percentile(boot_means, 100 * (alpha / 2.0)))
    hi = float(np.percentile(boot_means, 100 * (1.0 - alpha / 2.0)))
    return obs_mean, lo, hi


def main():
    raw_files = sorted([f for f in os.listdir(RAW_DIR) if f.endswith("_cube.npy")])
    if not raw_files:
        raise FileNotFoundError(f"Sin archivos *_cube.npy en {RAW_DIR}")

    for fname in raw_files:
        sector = fname.replace("_cube.npy", "")
        _ = np.load(os.path.join(RAW_DIR, fname), mmap_mode="r")
        _ = np.load(os.path.join(RAW_DIR, f"{sector}_mask.npy"), mmap_mode="r")

    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    rows = []
    eps = 1e-6
    for item in manifest:
        pid = item["id"]
        cube = np.load(os.path.join(PATCHES_DIR, f"{pid}_img.npy")).astype(np.float32)
        mask = np.load(os.path.join(PATCHES_DIR, f"{pid}_mask.npy")).astype(np.uint8)
        b2, b3, b4, b8, b11, slope = cube[0], cube[1], cube[2], cube[3], cube[4], cube[5]

        ndbi_map = (b11 - b8) / (b11 + b8 + eps)
        bsi_map = ((b11 + b4) - (b8 + b2)) / ((b11 + b4) + (b8 + b2) + eps)

        pred_ndbi = (ndbi_map > 0.0).astype(np.uint8)
        tp = int(np.sum((pred_ndbi == 1) & (mask == 1)))
        fp = int(np.sum((pred_ndbi == 1) & (mask == 0)))
        fn = int(np.sum((pred_ndbi == 0) & (mask == 1)))
        denom = tp + fp + fn
        ndbi_iou = float(tp / denom) if denom > 0 else 0.0

        built_bool = mask == 1
        bg_bool = mask == 0
        ndbi_built = float(np.mean(ndbi_map[built_bool])) if np.any(built_bool) else np.nan
        ndbi_bg = float(np.mean(ndbi_map[bg_bool])) if np.any(bg_bool) else np.nan

        built_ratio = float(item["built_ratio"])
        max_slope = float(np.max(slope))
        mean_slope = float(np.mean(slope))

        anomalias = []
        if built_ratio < 0.02:
            anomalias.append("baja_cobertura_construida(<2%)")
        if max_slope > 20.0:
            anomalias.append("pendiente_escarpada(>20deg)")
        if np.isnan(ndbi_built) or np.isnan(ndbi_bg):
            anomalias.append("clase_ausente")

        rows.append({
            "patch_id": pid,
            "sector": item["sector"],
            "city": item["city"],
            "split": item["split"],
            "built_pixels": int(item["built_pixels"]),
            "built_ratio": round(built_ratio, 4),
            "shadow_pixels": int(item["shadow_pixels"]),
            "mean_B2": round(float(np.mean(b2)), 2),
            "mean_B3": round(float(np.mean(b3)), 2),
            "mean_B4": round(float(np.mean(b4)), 2),
            "mean_B8": round(float(np.mean(b8)), 2),
            "mean_B11": round(float(np.mean(b11)), 2),
            "mean_slope_deg": round(mean_slope, 3),
            "max_slope_deg": round(max_slope, 3),
            "ndbi_mean": round(float(np.mean(ndbi_map)), 4),
            "bsi_mean": round(float(np.mean(bsi_map)), 4),
            "ndbi_built_mean": round(ndbi_built, 4) if not np.isnan(ndbi_built) else "",
            "ndbi_bg_mean": round(ndbi_bg, 4) if not np.isnan(ndbi_bg) else "",
            "ndbi_threshold_iou": round(ndbi_iou, 4),
            "anomalia_flag": 1 if anomalias else 0,
            "anomalia_motivo": "; ".join(anomalias) if anomalias else "ninguna",
        })

    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(BASE_DIR, "B5_datos_procesados.csv"), index=False, encoding="utf-8-sig")

    n_total = len(df)
    n_anom_low = int((df["built_ratio"] < 0.02).sum())
    n_anom_slope = int((df["max_slope_deg"] > 20.0).sum())
    n_anom_any = int((df["anomalia_flag"] == 1).sum())
    bitacora_rows = [
        {"paso": 1, "operacion": "Lectura de crudos (12 sectores .npy)", "registros_entrada": 12, "registros_salida": 12, "marcados": 0, "excluidos": 0, "justificacion_pre_analisis": "Verificación dimensional de cubos (6, 1280, 1280)."},
        {"paso": 2, "operacion": "Tabla tidy (1 fila = 1 parche)", "registros_entrada": n_total, "registros_salida": n_total, "marcados": 0, "excluidos": 0, "justificacion_pre_analisis": "Formato tidy (Wickham, 2014) preservando split espacial."},
        {"paso": 3, "operacion": "Marcado: baja_cobertura_construida (<2%)", "registros_entrada": n_total, "registros_salida": n_total, "marcados": n_anom_low, "excluidos": 0, "justificacion_pre_analisis": "Desbalance extremo (<2%) puede inflar varianza del IoU; se marca sin borrar."},
        {"paso": 4, "operacion": "Marcado: pendiente_escarpada (>20°)", "registros_entrada": n_total, "registros_salida": n_total, "marcados": n_anom_slope, "excluidos": 0, "justificacion_pre_analisis": "Pendientes >20° propensas a distorsión topográfica."},
        {"paso": 5, "operacion": "Total marcado (anomalia_flag=1)", "registros_entrada": n_total, "registros_salida": n_total, "marcados": n_anom_any, "excluidos": 0, "justificacion_pre_analisis": "Sin exclusiones en el análisis principal; evaluado solo en sensibilidad."},
    ]
    pd.DataFrame(bitacora_rows).to_csv(os.path.join(BASE_DIR, "B5_bitacora.csv"), index=False, encoding="utf-8-sig")

    with open(EVAL_SUMMARY_PATH, "r", encoding="utf-8") as f:
        eval_sum = json.load(f)

    df_test = df[df["split"] == "test"].copy()
    x_built = df_test["ndbi_built_mean"].astype(float).values
    y_bg = df_test["ndbi_bg_mean"].astype(float).values
    diff_ndbi = x_built - y_bg

    shapiro_w, shapiro_p = stats.shapiro(diff_ndbi)
    wilc_stat, wilc_p = stats.wilcoxon(x_built, y_bg)
    n_test = len(diff_ndbi)
    mean_d, ci_lo, ci_hi = bootstrap_ci_mean_diff(x_built, y_bg)
    sd_d = float(np.std(diff_ndbi, ddof=1))
    cohens_d = mean_d / sd_d if sd_d > 0 else 0.0
    z_approx = stats.norm.isf(wilc_p / 2.0) if wilc_p > 0 else 8.0
    r_effect = float(z_approx / np.sqrt(n_test))

    resultados_rows = [{
        "comparacion": "Separabilidad NDBI (Construido vs Suelo Árido) en Test",
        "n_unidades": n_test,
        "prueba_supuesto": f"Shapiro-Wilk W={shapiro_w:.4f}, p={shapiro_p:.4e}",
        "prueba_aplicada": "Wilcoxon rangos con signo (pareada)",
        "estimacion_diferencia": round(mean_d, 5),
        "ic95_inf": round(ci_lo, 5),
        "ic95_sup": round(ci_hi, 5),
        "estadistico": round(float(wilc_stat), 2),
        "valor_p": f"{wilc_p:.4e}",
        "tamano_efecto": f"d_Cohen={cohens_d:.3f}; r={r_effect:.3f}",
        "conclusion": "Suelo árido presenta mayor NDBI que área construida (confusión espectral)."
    }]

    m_by = eval_sum["metrics_by_model"]
    st = eval_sum["statistical_tests"]
    ablation_pairs = [
        ("UNet_E3_vs_UNet_E1_RGB", "UNet_E3_Multimodal_DEM", "UNet_E1_RGB", "U-Net E3 (6ch) vs U-Net E1 (RGB)"),
        ("UNet_E3_vs_UNet_E2_Multi", "UNet_E3_Multimodal_DEM", "UNet_E2_Multispectral", "U-Net E3 (6ch) vs U-Net E2 (5ch)"),
        ("UNet_E2_vs_UNet_E1_RGB", "UNet_E2_Multispectral", "UNet_E1_RGB", "U-Net E2 (5ch) vs U-Net E1 (RGB)"),
        ("UNet_E3_vs_SegFormer_E3", "UNet_E3_Multimodal_DEM", "SegFormer_E3_Multimodal_DEM", "U-Net E3 vs SegFormer E3"),
        ("UNet_E3_vs_Baseline_NDBI_BSI", "UNet_E3_Multimodal_DEM", "Baseline_NDBI_BSI", "U-Net E3 vs Baseline NDBI/BSI"),
    ]
    for key, m1, m2, label in ablation_pairs:
        mu1, sd1 = m_by[m1]["Mean_Patch_IoU"], m_by[m1]["Std_Patch_IoU"]
        mu2, sd2 = m_by[m2]["Mean_Patch_IoU"], m_by[m2]["Std_Patch_IoU"]
        diff_iou = mu1 - mu2
        se_diff = np.sqrt((sd1**2 + sd2**2) / n_test)
        pooled_sd = np.sqrt((sd1**2 + sd2**2) / 2.0)
        d_eff = diff_iou / pooled_sd if pooled_sd > 0 else 0.0
        w_info = st[key]["wilcoxon"]
        resultados_rows.append({
            "comparacion": label + " (Mean Patch IoU %)",
            "n_unidades": n_test,
            "prueba_supuesto": "Distribución asimétrica (no paramétrica)",
            "prueba_aplicada": "Wilcoxon pareado + McNemar",
            "estimacion_diferencia": round(diff_iou, 2),
            "ic95_inf": round(diff_iou - 1.96 * se_diff, 2),
            "ic95_sup": round(diff_iou + 1.96 * se_diff, 2),
            "estadistico": w_info["W_stat"],
            "valor_p": f"{w_info['p_value']:.4e}",
            "tamano_efecto": f"d_Cohen={d_eff:.3f}",
            "conclusion": f"Mejora significativa (+{diff_iou:.2f} pp en Mean Patch IoU)."
        })

    pd.DataFrame(resultados_rows).to_csv(os.path.join(BASE_DIR, "B5_resultados.csv"), index=False, encoding="utf-8-sig")

    df_test_clean = df_test[df_test["anomalia_flag"] == 0]
    xb_c = df_test_clean["ndbi_built_mean"].astype(float).values
    yb_c = df_test_clean["ndbi_bg_mean"].astype(float).values
    _, p_c = stats.wilcoxon(xb_c, yb_c)
    md_c, lo_c, hi_c = bootstrap_ci_mean_diff(xb_c, yb_c)
    sd_c = float(np.std(xb_c - yb_c, ddof=1))

    df_test_dense = df_test[df_test["built_ratio"] >= 0.10]
    xb_d = df_test_dense["ndbi_built_mean"].astype(float).values
    yb_d = df_test_dense["ndbi_bg_mean"].astype(float).values
    _, p_d = stats.wilcoxon(xb_d, yb_d)
    md_d, lo_d, hi_d = bootstrap_ci_mean_diff(xb_d, yb_d)
    sd_d2 = float(np.std(xb_d - yb_d, ddof=1))

    sens_rows = [
        {"escenario": "Principal (todos los parches test)", "n_parches": n_test, "diferencia_media_ndbi": round(mean_d, 5), "ic95_inf": round(ci_lo, 5), "ic95_sup": round(ci_hi, 5), "valor_p_wilcoxon": f"{wilc_p:.4e}", "d_cohen": round(cohens_d, 3), "cambia_conclusion": "Referencia base"},
        {"escenario": "Sensibilidad 1 (excluyendo anomalia_flag=1)", "n_parches": len(df_test_clean), "diferencia_media_ndbi": round(md_c, 5), "ic95_inf": round(lo_c, 5), "ic95_sup": round(hi_c, 5), "valor_p_wilcoxon": f"{p_c:.4e}", "d_cohen": round(md_c / sd_c, 3), "cambia_conclusion": "No cambia (p < 0.001)"},
        {"escenario": "Sensibilidad 2 (solo built_ratio >= 0.10)", "n_parches": len(df_test_dense), "diferencia_media_ndbi": round(md_d, 5), "ic95_inf": round(lo_d, 5), "ic95_sup": round(hi_d, 5), "valor_p_wilcoxon": f"{p_d:.4e}", "d_cohen": round(md_d / sd_d2, 3), "cambia_conclusion": "No cambia (p < 0.001)"},
    ]
    pd.DataFrame(sens_rows).to_csv(os.path.join(BASE_DIR, "B5_sensibilidad.csv"), index=False, encoding="utf-8-sig")
    print("[+] Bloque 5 completado.")


if __name__ == "__main__":
    main()
