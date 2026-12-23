# Interpretación de Figuras — Bloque 6

## Figura 1 (`B6_fig1.png`): Comparación de IoU promedio por parche (± IC 95 %)
- **Observado:** En los 195 parches de prueba, `NDBI/BSI` obtiene `10.59 %` (±0.96 %) de `Mean_Patch_IoU`. `U-Net` sube de `87.06 %` (±0.82 %) en `E1 (RGB)` a `90.56 %` (±0.33 %) en `E2 (Multiespectral)` y alcanza `91.97 %` (±0.36 %) en `E3 (Multimodal + DEM)`, mientras `SegFormer` pasa de `74.18 %` (`E1`) a `79.72 %` (`E2`) y baja a `77.09 %` (`E3`).
- **Inferido:** Los intervalos de confianza disjuntos muestran que la fusión espectral-topográfica en `U-Net E3` supera de forma consistente a RGB y al umbral clásico; el menor rendimiento de `SegFormer` en `E3` sugiere que los *transformers* requieren mayor volumen de entrenamiento para asimilar el canal continuo de pendiente.

## Figura 2 (`B6_fig2.png`): Distribución de área construida y pendiente por partición
- **Observado:** La proporción construida por parche mantiene medianas cercanas entre `train` (753 parches), `val` (196) y `test` (195), con `72` parches por debajo de `2 %` marcados como baja cobertura sin eliminar. La pendiente media por parche se concentra entre `2.8°` y `5.8°` en las tres particiones.
- **Inferido:** La similitud distribucional indica que el *spatial split* por sectores no introdujo sesgos de cobertura ni de relieve entre entrenamiento y prueba, aunque la ausencia de pendientes medias elevadas (>20°) obliga a validar la generalización sobre laderas escarpadas reales.
