<div align="center">
  <img src="assets/banner.svg" alt="Banner SIS233 - Segmentación Multimodal en Puno y Juliaca" width="100%"/>
</div>

<div align="center">

[![UNAP](https://img.shields.io/badge/UNAP-FIMEES%20%C2%B7%20Ing.%20Sistemas-0f3460?style=for-the-badge)](https://portal.unap.edu.pe/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](requirements.txt)
[![PyTorch](https://img.shields.io/badge/PyTorch-U--Net%20%7C%20SegFormer-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](Bloque%204/B4_resultados_brutos.csv)
[![IoU](https://img.shields.io/badge/Test%20IoU%20(U--Net%20E3)-92.57%25-00b4d8?style=for-the-badge)](Bloque%205/B5_resultados.csv)
[![Licencia](https://img.shields.io/badge/Licencia-MIT%20%2F%20CC%20BY--NC--SA%204.0-2ecc71?style=for-the-badge)](#licencia)

**Examen Final Integrador — SIS233 Trabajo de Investigación (Semestre 2026-II)**  
**Tesista:** Cristian Darwin Flores Cueva · **Docente:** Mtro. Aldo Hernán Zanabria Galvez

📄 **[Descargar Informe Compilado en Word (APA 7)](informe/Informe.docx)** · 📦 **[Manifiesto SHA-256 (`manifest.json`)](manifest.json)**

</div>

---

## 🎯 Propósito del Proyecto

Evaluar en qué medida un pipeline reproducible de **segmentación semántica multimodal** (`U-Net` ResNet-34 y `SegFormer` MiT-B0) alimentado con bandas ópticas **Sentinel-2 MSI L2A** corregidas topográficamente (`SCS+C`) y pendiente derivada del **DEM Copernicus GLO-30** (`10 m`, `EPSG:32719`) mejora la delimitación de áreas físicas construidas bajo **confusión espectral y relieve accidentado** en **Puno y Juliaca**.

```mermaid
flowchart LR
    A["🛰️ Datos Crudos<br/>12 Sectores (.npy)<br/>SHA-256 Verificado"] --> B["📐 Preparación Tidy<br/>1 144 Parches (256×256)<br/>Spatial Split 8/2/2"]
    B --> C["🧠 Ablación Multimodal<br/>NDBI/BSI · E1 (RGB)<br/>E2 (5ch) · E3 (6ch+DEM)"]
    C --> D["📊 Inferencia Estadística<br/>Wilcoxon · IC 95% Bootstrap<br/>Sensibilidad (n=195)"]
    D --> E["📈 Visualización & CTA<br/>Figuras 300 DPI<br/>Manifiesto SHA-256"]
```

---

## 📊 Resultados Principales (Conjunto de Prueba Independiente, $n = 195$ parches)

| Modelo / Configuración | Canales | IoU Global (%) | Mean Patch IoU ± DE (%) | F1-Score (%) | Kappa |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Umbral Espectral (`NDBI / BSI`)** | Índices | 10.59 | 10.59 ± 6.87 | 19.16 | -0.3327 |
| **SegFormer `E1` (RGB)** | 3 | 75.66 | 74.18 ± 6.66 | 86.14 | 0.8049 |
| **SegFormer `E2` (Multiespectral)** | 5 | 80.77 | 79.72 ± 3.69 | 89.36 | 0.8517 |
| **SegFormer `E3` (Multimodal + DEM)** | 6 | 78.04 | 77.09 ± 3.50 | 87.67 | 0.8271 |
| **U-Net `E1` (RGB)** | 3 | 88.71 | 87.06 ± 5.81 | 94.02 | 0.9180 |
| **U-Net `E2` (Multiespectral)** | 5 | 91.19 | 90.56 ± 2.38 | 95.39 | 0.9371 |
| **U-Net `E3` (Multimodal + DEM)** 🏆 | **6** | **92.57** | **91.97 ± 2.54** | **96.14** | **0.9475** |

<div align="center">
  <img src="Bloque%206/B6_fig1.png" alt="Comparación de IoU por parche" width="49%"/>
  <img src="Bloque%206/B6_fig2.png" alt="Distribución de área construida y pendiente" width="49%"/>
</div>

---

## 🗂️ Estructura de Evidencias por Bloques

<details open>
<summary><b>Ver detalle completo de los 9 Bloques y entregables</b></summary>

| Bloque | Carpeta | Archivos Principales | Descripción |
| :---: | :--- | :--- | :--- |
| **1** | [`Bloque 1/`](Bloque%201/) | `B1_matriz_antecedentes.csv`, `B1_bitacora_busqueda.md`, `B1_estado_del_arte.md`, `B1_verificacion.png` | 31 fuentes revisadas por pares, bitácora en 5 bases, estado del arte (194 palabras) y verificación en vivo de DOIs. |
| **2** | [`Bloque 2/`](Bloque%202/) | `B2_diccionario_datos.csv`, `B2_validez_confiabilidad.md`, `B2_ficha_FAIR.md` | Diccionario de 15 variables, control experimental (*spatial split*) y metadatos FAIR (Wilkinson et al., 2016). |
| **3** | [`Bloque 3/`](Bloque%203/) | `B3_hashes_crudos.txt`, `B3_ficha_recoleccion.md`, `B3_plan_proteccion_datos.md` | Hashes SHA-256 de los 36 archivos crudos `.npy`, ficha de recolección y plan sin PII (Ley N° 29733). |
| **4** | [`Bloque 4/`](Bloque%204/) | `B4_ejecucion_limpia.md`, `B4_diseno_experimental.md`, `B4_resultados_brutos.csv` | Registro en entorno limpio (`seed=42`), 4 amenazas a la validez y resultados brutos de los 7 modelos. |
| **5** | [`Bloque 5/`](Bloque%205/) | `B5_preparar_analizar.py`, `B5_datos_procesados.csv`, `B5_bitacora.csv`, `B5_resultados.csv`, `B5_sensibilidad.csv` | Dataset *tidy* (1 144 parches), 72 anomalías marcadas sin borrar, Wilcoxon, IC 95 % bootstrap y sensibilidad. |
| **6** | [`Bloque 6/`](Bloque%206/) | `B6_generar_figuras.py`, `B6_fig1.png`, `B6_fig2.png`, `B6_interpretacion.md`, `B6_trazabilidad.csv` | Figuras a 300 DPI, interpretación (observado vs. inferido) y trazabilidad hacia el crudo. |
| **7** | [`Bloque 7/`](Bloque%207/) | `B7_matriz_objetivo_hallazgo.csv`, `B7_discusion_conclusiones.md` | Matriz objetivo–hallazgo–afirmación, discusión (307 palabras), 3 conclusiones y 2 líneas futuras. |
| **8** | [`Bloque 8/`](Bloque%208/) | `B8_resumen_abstract.md`, `B8_revista_objetivo.md`, `B8_metodos.md`, `B8_declaracion_IA.md` | Resumen/Abstract, *Remote Sensing* (MDPI), métodos (262 palabras) y Anexo 01 de IA. |
| **9** | [`Bloque 9/`](Bloque%209/) | `B9_autoevaluacion_CTA.csv`, `B9_sustentacion.md` | Autoevaluación CTA (E1–E8), guion de sustentación de 5 min y 3 preguntas anticipadas. |
| **Informe** | [`informe/`](informe/) | [`Informe.docx`](informe/Informe.docx) | Informe compilado en formato APA 7 con carátula oficial UNAP. |

</details>

---

## ⚙️ Reproducción en Entorno Limpio

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python "Bloque 5\B5_preparar_analizar.py"
python "Bloque 6\B6_generar_figuras.py"
python -I manifest.py .
```

---

## 📜 Licencia

- **Código fuente:** [MIT License](https://opensource.org/licenses/MIT)
- **Documentación y datos derivados:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
