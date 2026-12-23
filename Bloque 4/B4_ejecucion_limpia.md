# Registro de Ejecución en Entorno Limpio — Bloque 4

**Fecha:** 2026-12-21 | **Entorno:** Python 3.10+ (Windows 11, CPU), `requirements.txt`, `seed = 42`.

## Qué corrió
1. Verificación de los **36 archivos crudos** en `Articulo/data/raw/` mediante `Bloque 3/B3_hashes_crudos.txt`.
2. Carga del manifiesto (`1 144` parches: `753` train, `196` val, `195` test) y métricas de evaluación (`Articulo/results/evaluation_metrics_summary.json`).
3. Ejecución completa de `Bloque 5/B5_preparar_analizar.py` (formato *tidy*, detección de anomalías, pruebas de Wilcoxon, IC 95 % bootstrap y sensibilidad) y `Bloque 6/B6_generar_figuras.py` (figuras a 300 DPI).

## Qué falló y cómo se resolvió
- **Falta de `openpyxl` y ausencia de `.git`:** Se leyó `B1_matriz_antecedentes.xlsx` con `zipfile` + `xml.etree.ElementTree` de la biblioteca estándar para exportar `B1_matriz_antecedentes.csv`. Al no existir historial Git en la raíz `Tesis/`, se declaró la versión `v1.0.0-calib-20261221` respaldada por hashes SHA-256 en lugar de inventar un commit.
- **Sombra cero en datos calibrados:** Se detectó `shadow_pixels = 0` en los 12 sectores (`Shadow_FPR_pct = 0.0`). Se registró el hallazgo como limitación abierta en Bloques 2, 4, 7 y 9 sin alterar los datos crudos.
