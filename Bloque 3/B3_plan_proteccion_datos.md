# Plan de Gestión y Protección de Datos — Bloque 3

## 1. Datos personales o sensibles
**Ninguno.** El dataset contiene exclusivamente matrices numéricas geoespaciales a `10 m/píxel` (reflectancia `B2, B3, B4, B8, B11`, pendiente `DEM_Slope_Deg` y máscaras binarias `0/1`). A esa resolución espacial es imposible identificar personas, viviendas individuales con datos nominativos o situación legal.

## 2. Anonimización y consentimiento
El objeto de estudio se restringe a cobertura física construida, sin encuestas, datos biomédicos ni atributos socioeconómicos. No aplica consentimiento informado de sujetos humanos ni tratamiento de PII (Ley N° 29733 del Perú). Las capas vectoriales de referencia previstas para la fase real (OSM, SIGRID-CENEPRED, COFOPRI) son datos públicos agregados.

## 3. Respaldo e inmutabilidad
- Los crudos en `Articulo/data/raw/` permanecen intactos bajo verificación SHA-256 (`B3_hashes_crudos.txt`).
- Respaldo en tres niveles: disco local de trabajo, copia sincronizada en Google Drive (`Tesis_Dataset_Puno_Juliaca`) y paquete `.zip` final con manifiesto de hashes.
