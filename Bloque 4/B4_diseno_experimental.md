# Ficha de Diseño Experimental y Amenazas a la Validez — Bloque 4

## Hipótesis
- **H.G. / H.E.1:** Integrar bandas NIR (`B8`), SWIR1 (`B11`) corregidas con `SCS+C` y pendiente del DEM Copernicus GLO-30 (`E2`, `E3`) mejora el `IoU` frente a RGB (`E1`) y al umbral `NDBI/BSI`.
- **H.E.2:** El aprendizaje por transferencia mantiene controlada la brecha de generalización (`|IoU_train - IoU_val| <= 0.10`) en particiones espacialmente disjuntas.
- **H.E.3:** El modelo multimodal `E3` reduce los falsos positivos en sombra orográfica (`Shadow_FPR_pct`) respecto a `NDBI/BSI`.

## Variables y Condiciones Comparadas
- **Variable independiente (4 tratamientos):** `Baseline_NDBI_BSI`, `E1_RGB` (3 ch), `E2_Multispectral` (5 ch) y `E3_Multimodal_DEM` (6 ch), evaluados en `U-Net` (ResNet-34) y `SegFormer` (MiT-B0).
- **Variable dependiente:** `IoU` (primaria), `F1-Score`, `Precisión`, `Recall`, `OA`, `Kappa` y `Shadow_FPR_pct`.
- **Unidades de evaluación:** `195` parches independientes en `test` (`Puno_Cancharani` y `Juliaca_Cerro_Colorado`), elegidos para garantizar potencia estadística en la prueba pareada de Wilcoxon ($\alpha = 0.05$) y >12.7 millones de píxeles en McNemar.

## Amenazas a la Validez y Control
1. **Validez interna (fuga espacial):** Parches solapados al 20 % podrían contaminar `train` y `test`. *Control:* partición estricta por sectores disjuntos (`8/2/2`) y normalización z-score ajustada solo en `train`.
2. **Validez externa (datos calibrados):** Los crudos actuales son sintéticos calibrados, no escenas satelitales reales. *Control:* se declara la versión `v1.0.0-sintetico-calibrado` y se incluye el protocolo GEE/QGIS para sustitución directa.
3. **Validez de constructo:** El fondo árido (>70 %) infla la exactitud global (`OA`), y la informalidad legal no es visible desde satélite. *Control:* `IoU` como métrica rectora y delimitación estricta a cobertura física construida.
4. **Validez de conclusión estadística:** El IoU por parche es no normal y los píxeles tienen autocorrelación. *Control:* prueba de Shapiro-Wilk, Wilcoxon pareado no paramétrico por parche y reporte de IC 95 % + tamaño del efecto ($d$ de Cohen).
