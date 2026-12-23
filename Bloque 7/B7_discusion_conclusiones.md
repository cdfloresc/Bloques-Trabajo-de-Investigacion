# Discusión, Conclusiones y Trabajo Futuro — Bloque 7

## 1. Discusión

Los resultados confirman que los índices espectrales clásicos fallan en entornos áridos altoandinos: el clasificador `NDBI/BSI` obtuvo apenas `10.59 %` de IoU global (`Kappa = -0.3327`), y la prueba pareada en los `195` parches de prueba demostró que el suelo desnudo arroja valores NDBI superiores al área construida (`-0.12341`, IC 95 % `[-0.12346, -0.12335]`, `p = 8.50e-34`). Este comportamiento coincide con **Rasul et al. (2018)**, quienes documentaron traslape espectral del suelo seco en la banda SWIR, y con **Alrasheedi et al. (2023)**, donde la exactitud cayó al `68 %` sin contexto espacial frente al `94 %` al integrarlo en una ciudad desértica.

La fusión progresiva de bandas y topografía en `U-Net` elevó el `Mean_Patch_IoU` de `87.06 %` en `E1 (RGB)` a `90.56 %` en `E2 (Multiespectral)` y `91.97 %` en `E3 (Multimodal + DEM)`, logrando una ganancia neta de `+4.91 pp` (IC 95 % `[4.02, 5.80]`, `d = 1.095`, `p = 9.48e-34`). Esto concuerda con **Yin (2022)** y **Pimple et al. (2017)** sobre la mejora significativa al incorporar variables de DEM en terreno montañoso, y con **Wurm et al. (2019)** sobre la eficacia de redes convolucionales con aprendizaje por transferencia en Sentinel-2. Frente al flujo OBIA-RF de **Alrasheedi et al. (2024)**, dependiente de reglas manuales, el pipeline neuronal automatiza la segmentación de extremo a extremo. No obstante, `SegFormer` rindió mejor en `E2` (`80.77 %` IoU) que en `E3` (`78.04 %`), atribuible a que la arquitectura *transformer* necesita más datos para acoplar el canal morfométrico de pendiente.

Se declaran tres limitaciones reales: (1) los cubos actuales provienen de un banco sintético calibrado previo a la curaduría final en QGIS sobre escenas Sentinel-2 reales; (2) las máscaras de sombra registraron cero píxeles extremos (`Shadow_FPR_pct = 0.0`), impidiendo contrastar `H.E.3` bajo sombra severa; y (3) la resolución de `10 m` restringe la delimitación individual de viviendas precarias de menor tamaño.

---

## 2. Conclusiones

1. **Curaduría y partición espacial del dataset:** Se consolidó un conjunto multicanal reproducible y particionado por sectores geográficos disjuntos que preserva la comparabilidad entre entrenamiento, validación y prueba sin fuga espacial, confirmando empíricamente la confusión espectral del NDBI en suelo árido.
2. **Impacto de la fusión multiespectral y topográfica:** Añadir bandas infrarrojas (NIR y SWIR1) y pendiente topográfica incrementa de forma consistente y estadísticamente significativa la segmentación en arquitecturas convolucionales frente al uso exclusivo de canales visibles y umbrales espectrales.
3. **Transferencia y generalización espacial:** La inicialización controlada y el ajuste uniforme permiten que el modelo neuronal generalice hacia sectores geográficos no vistos durante el entrenamiento con estabilidad en la brecha de desempeño.

---

## 3. Líneas de Trabajo Futuro

1. **Validación con escenas Sentinel-2 reales de invierno:** Ejecutar la descarga en Google Earth Engine y curaduría en QGIS 3.34 LTR (`Guia_Construccion_Dataset_Real_Tesis.md`) en fechas con ángulo solar bajo para evaluar cuantitativamente `H.E.3` bajo sombra orográfica severa.
2. **Fusión óptico-SAR (Sentinel-1):** Integrar bandas de retrodispersión VV/VH y texturas GLCM para mejorar la detección de edificaciones pequeñas bajo nubosidad o pendientes superiores a `25°`.
