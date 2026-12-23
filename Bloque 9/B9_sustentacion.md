# Esquema de Sustentación de 5 Minutos y Preguntas Anticipadas — Bloque 9

## Guion de Sustentación (5 Minutos)
- **0:00–1:00 | Problema:** En laderas y periferias áridas de Puno y Juliaca (>3 820 m s. n. m.), los materiales de autoconstrucción (adobe, piedra, calamina oxidada) se confunden espectralmente con el suelo desnudo en estiaje; los índices clásicos como `NDBI/BSI` fracasan (IoU de `10.59 %`).
- **1:00–2:15 | Método:** Pipeline reproducible de segmentación semántica a `10 m` (`EPSG:32719`) que integra cinco bandas Sentinel-2 corregidas topográficamente (`SCS+C`: B2, B3, B4, B8, B11) y pendiente del DEM Copernicus GLO-30. Se particionaron `1 144` parches (`256 × 256`) por sectores geográficos disjuntos (`753` train, `196` val, `195` test), evaluando `U-Net` (ResNet-34) y `SegFormer` (MiT-B0) en ablación (`E1 RGB`, `E2 Multi`, `E3 Multimodal+DEM`).
- **2:15–3:30 | Resultado principal:** En prueba independiente (`n = 195`), `U-Net E3 (6 canales)` alcanzó `92.57 %` de IoU global y `91.97 % ± 0.36 %` (IC 95 %) de IoU promedio por parche, superando en `+4.91 pp` (IC 95 % `[4.02, 5.80]`, `p = 9.48e-34`, `d = 1.095`) a `U-Net E1 (RGB)` y en `+81.38 pp` a `NDBI/BSI`. La sensibilidad confirmó la invariancia de la conclusión al excluir parches de baja densidad.
- **3:30–4:20 | Limitación principal:** Los crudos actuales (`v1.0.0-sintetico-calibrado`) carecen de sombras orográficas extremas (`Shadow_FPR_pct = 0.0`), por lo que `H.E.3` queda abierta a validación en escenas reales de invierno.
- **4:20–5:00 | Siguiente paso:** Ejecutar la descarga GEE y curaduría QGIS (`Guia_Construccion_Dataset_Real_Tesis.md`) para evaluar el modelo sobre escenas Sentinel-2 reales de estiaje.

## Tres Preguntas Difíciles y Respuestas
1. **¿Cómo garantiza que ese 92.57 % de IoU no caiga al usar imágenes Sentinel-2 reales?**  
   No extrapolamos el `92.57 %` a datos reales; declaramos en `B2` y `B7` que es un banco calibrado para validar el diseño sin fuga espacial (*spatial split*) y la ganancia relativa de la fusión multimodal (`+4.91 pp` sobre RGB). El pipeline ingiere directamente los `.tif` reales de GEE sin cambiar la arquitectura.
2. **¿Por qué SegFormer mejoró de E1 (75.66 %) a E2 (80.77 %), pero bajó en E3 (78.04 %)?**  
   A diferencia de las convoluciones 2D de `U-Net`, los *transformers* jerárquicos (MiT-B0) carecen de sesgo inductivo local y requieren más datos para alinear un sexto canal morfométrico continuo (pendiente) con cinco canales reflectivos.
3. **¿El `Shadow_FPR_pct = 0.0` indica perfección en sombras?**  
   No: al auditar `*_shadow.npy` (`B5_datos_procesados.csv`) verificamos `shadow_pixels = 0` en los 12 sectores actuales. Por honestidad metodológica declaramos `H.E.3` pendiente de contraste en escenas reales con `cos(i) < 0.42`.
