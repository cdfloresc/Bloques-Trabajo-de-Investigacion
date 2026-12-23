# Evidencias del Examen Final Integrador — SIS233

**Proyecto:** Modelo de aprendizaje profundo multimodal para segmentar áreas construidas en laderas y zonas áridas de Puno y Juliaca mediante imágenes satelitales y datos topográficos.  
**Estudiante:** Cristian Darwin Flores Cueva | **UNAP — FIMEES — Ingeniería de Sistemas (2026-II)**

## Estructura por Carpetas
- `Bloque 1/` — `B1_matriz_antecedentes.xlsx`, `B1_matriz_antecedentes.csv`, `B1_bitacora_busqueda.md`, `B1_estado_del_arte.md`, `B1_verificacion.png`
- `Bloque 2/` — `B2_diccionario_datos.csv`, `B2_validez_confiabilidad.md`, `B2_ficha_FAIR.md`
- `Bloque 3/` — `B3_hashes_crudos.txt`, `B3_ficha_recoleccion.md`, `B3_plan_proteccion_datos.md`
- `Bloque 4/` — `B4_ejecucion_limpia.md`, `B4_diseno_experimental.md`, `B4_resultados_brutos.csv`
- `Bloque 5/` — `B5_preparar_analizar.py`, `B5_datos_procesados.csv`, `B5_bitacora.csv`, `B5_resultados.csv`, `B5_sensibilidad.csv`
- `Bloque 6/` — `B6_generar_figuras.py`, `B6_fig1.png`, `B6_fig2.png`, `B6_interpretacion.md`, `B6_trazabilidad.csv`
- `Bloque 7/` — `B7_matriz_objetivo_hallazgo.csv`, `B7_discusion_conclusiones.md`
- `Bloque 8/` — `B8_resumen_abstract.md`, `B8_revista_objetivo.md`, `B8_metodos.md`, `B8_declaracion_IA.md`
- `Bloque 9/` — `B9_autoevaluacion_CTA.csv`, `B9_sustentacion.md`
- Raíz — `README.md`, `requirements.txt`, `manifest.py`, `manifest.json`, `GUIA_QUE_FALTA_Y_FOTOS.md`

## Ejecución en Entorno Limpio
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python "Bloque 5\B5_preparar_analizar.py"
python "Bloque 6\B6_generar_figuras.py"
python -I manifest.py .
```

**Datos crudos:** `../Articulo/data/raw/*.npy` (intactos, verificados en `Bloque 3/B3_hashes_crudos.txt`).  
**Licencia:** Código bajo MIT; documentación y datos derivados bajo CC BY-NC-SA 4.0.
