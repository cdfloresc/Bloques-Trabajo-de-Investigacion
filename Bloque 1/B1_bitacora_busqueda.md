# Bitácora de Búsqueda Bibliográfica — Bloque 1

**Proyecto:** Modelo de aprendizaje profundo multimodal para segmentar áreas construidas en laderas y zonas áridas de Puno y Juliaca mediante imágenes satelitales y datos topográficos.  
**Estudiante:** Cristian Darwin Flores Cueva | **Actualización:** 2026-12-21

## Criterios de Selección
Artículos revisados por pares (Scopus, WoS, IEEE Xplore, MDPI, Elsevier, Springer, ACM) publicados entre 2013 y 2026 sobre segmentación de áreas construidas/asentamientos informales en entornos áridos o montañosos, confusión espectral, fusión Sentinel-2 + DEM y corrección topográfica.

## Registro de Búsquedas

| ID | Fecha | Base de Datos | Ecuación de Búsqueda | Filtro | Hallados | Seleccionados |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| B-01 | 2026-04-10 | IEEE Xplore | `("informal settlements" OR "slums" OR "built-up") AND ("deep learning" OR "semantic segmentation" OR "OBIA") AND ("arid" OR "Sentinel-2" OR "VHR")` | Revistas y congresos (2017–2026) | 142 | 7 |
| B-02 | 2026-04-12 | ScienceDirect | `("semantic segmentation" OR "fully convolutional") AND ("slums" OR "informal settlements" OR "topographic correction") AND ("Sentinel-2" OR "Landsat")` | Artículos de investigación (2017–2026) | 189 | 6 |
| B-03 | 2026-04-15 | MDPI | `("built-up" OR "bare-soil" OR "informal settlements" OR "Sentinel-2") AND ("dry climates" OR "arid" OR "topographic correction")` | Artículos Open Access (2017–2026) | 215 | 11 |
| B-04 | 2026-04-18 | Copernicus / ISPRS | `("Sentinel-1" OR "Sentinel-2") AND ("informal urban" OR "data fusion") AND ("Lima" OR "deep learning")` | Revisados por pares (2019–2024) | 38 | 2 |
| B-05 | 2026-04-20 | Springer / Taylor & Francis / ACM | `("topographic correction" OR "shadow detection" OR "multi-index" OR "XGBoost") AND ("remote sensing" OR "urban")` | Artículos y actas (2013–2020) | 94 | 5 |

**Total en `B1_matriz_antecedentes.csv`:** 31 fuentes con DOI.

## Verificación en Vivo (2026-12-21)
1. `https://doi.org/10.1109/JSTARS.2024.3450844`: Resuelve a *IEEE JSTARS* (Vol. 17, 2024). Se corrigió la autoría errónea (`Fallatah et al.`) a **Alrasheedi, K. G., Dewan, A., & El-Mowafy, A. (2024)**.
2. `https://doi.org/10.3390/rs15153895`: Resuelve a *Remote Sensing* (MDPI, 2023), Alrasheedi et al. Respalda la caída de exactitud a 68 % sin contexto frente a 94 % con textura y conocimiento local.
3. `https://doi.org/10.3390/land7030081`: Resuelve a *Land* (MDPI, 2018), Rasul et al. Respalda la falla del NDBI en clima seco (SWIR) y el desempeño de DBI (93 %) y DBSI (92 %).
4. `https://doi.org/10.1016/j.isprsjprs.2019.02.006`: Resuelve a *ISPRS J. Photogramm. Remote Sens.* (2019), Wurm et al. Respalda la segmentación con FCN y Transfer Learning sobre Sentinel-2.
