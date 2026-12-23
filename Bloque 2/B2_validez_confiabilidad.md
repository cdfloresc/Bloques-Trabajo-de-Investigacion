# Ficha de Validez, Confiabilidad y Control Experimental — Bloque 2

**Estudio:** Experimental cuantitativo sobre segmentación semántica geoespacial (`U-Net` ResNet-34, `SegFormer` MiT-B0 y línea base `NDBI/BSI`).

## 1. Qué mide el artefacto
Evalúa la correspondencia espacial a `10 m` por píxel entre áreas físicas construidas predichas y la máscara de referencia (`mask`) mediante **IoU** (métrica rectora), **F1-Score**, **Precisión**, **Recall**, **Exactitud Global (OA)**, **Kappa** y **Tasa de Falsos Positivos en sombra (`Shadow_FPR_pct`)**.

## 2. Evidencia de validez y confiabilidad
- **Validez de constructo:** Se segmenta únicamente cobertura física construida a `10 m`, sin inferir tenencia legal desde el satélite. Las bandas (`B2, B3, B4, B8, B11`) y la pendiente (`DEM_Slope_Deg`) siguen firmas BOA de estiaje (Rasul et al., 2018; Yin, 2022).
- **Control de fuga espacial (*Spatial Split*):** Partición estricta por sectores geográficos disjuntos (`8` train = 753 parches, `2` val = 196, `2` test = 195; total `1 144` parches en `dataset_manifest.json`).
- **Confiabilidad:** Semilla fija (`seed = 42`), normalización z-score ajustada solo en `train` (`normalization_stats.json`) y contraste no paramétrico pareado (`Wilcoxon` sobre 195 parches y `McNemar` por píxel, `p < 0.001`).

## 3. Controles del protocolo
Grilla unificada a `10 m` (`EPSG:32719`), parches de `256 × 256` píxeles y misma función de pérdida (`Tversky Loss`) y parada temprana entre `E1 (RGB, 3 ch)`, `E2 (Multiespectral, 5 ch)` y `E3 (Multimodal + Pendiente, 6 ch)`.

## 4. Pendiente declarado
- Los 36 archivos en `Articulo/data/raw/` provienen del banco sintético calibrado (`01_experimento_segmentacion_multimodal_sintetico.ipynb`); falta reemplazarlos por escenas reales Sentinel-2 L2A + DEM GLO-30 curadas en QGIS (`Guia_Construccion_Dataset_Real_Tesis.md`).
- En los datos actuales `shadow_pixels = 0`, por lo que `H.E.3` requiere escenas reales de invierno con sombras severas (`cos(i) < 0.42`).
