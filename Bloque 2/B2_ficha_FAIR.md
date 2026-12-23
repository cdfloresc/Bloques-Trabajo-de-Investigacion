# Ficha de Metadatos FAIR Mínimos — Bloque 2

Conforme a los principios FAIR (*Findable, Accessible, Interoperable, Reusable*) establecidos por **Wilkinson et al. (2016)** (`https://doi.org/10.1038/sdata.2016.18`):

| Principio FAIR | Campo de Metadato | Valor Declarado en el Proyecto |
| :--- | :--- | :--- |
| **F (Findable / Localizable)** | **Identificador persistente** | Identificador interno de versión y proyecto: `urn:unap:fimees:sis233:puno-juliaca-builtup:v1.0-calib` (pendiente de depósito final en Repositorio Institucional UNAP / Zenodo DOI al concluir la tesis). |
| **F (Findable / Localizable)** | **Metadatos descriptivos** | Título, autor (`Cristian Darwin Flores Cueva`), 12 sectores geográficos en Puno y Juliaca (`EPSG:32719`), 6 canales (`B2, B3, B4, B8, B11, DEM_Slope_Deg`), diccionario de datos (`B2_diccionario_datos.csv`) y manifiesto JSON (`dataset_manifest.json`). |
| **A (Accessible / Accesible)** | **Protocolo y licencia** | Repositorio local reproducible con acceso abierto académico. Licencia propuesta para datos derivados y código: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** y código bajo **MIT License**. |
| **I (Interoperable / Interoperable)** | **Formatos abiertos** | Matrices numéricas estándar abiertas **NumPy (`.npy`)**, metadatos en **JSON (`.json`)**, tablas en **CSV UTF-8 (`.csv`)**, documentación en **Markdown (`.md`)**; compatible con Python 3.10+, PyTorch, GDAL/Rasterio y QGIS 3.34 LTR. |
| **R (Reusable / Reutilizable)** | **Procedencia (Provenance)** | Generado por `Articulo/notebook/01_experimento_segmentacion_multimodal_sintetico.ipynb` (semilla `42`), modelando firmas BOA de **Sentinel-2 MSI L2A** (ESA/Copernicus) y pendiente del **DEM Copernicus GLO-30**; integridad verificada mediante hashes SHA-256 en `B3_hashes_crudos.txt`. |
| **R (Reusable / Reutilizable)** | **Versión** | `v1.0.0-sintetico-calibrado` (fecha de verificación: `2026-12-21`). |
