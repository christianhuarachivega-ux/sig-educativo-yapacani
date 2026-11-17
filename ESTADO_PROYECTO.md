# 📌 ESTADO DEL PROYECTO: SIG DEL EQUIPAMIENTO EDUCATIVO URBANO DE VILLA YAPACANÍ

**Fecha de Evaluación y Cierre de Intervención:** 10 de noviembre de 2026  
**Autoridad de Dirección:** Equipo de desarrollo académico (usuario + ChatGPT)  
**Agente Implementador:** Antigravity  
**Veredicto de Calificación:** **APTO CON LIMITACIONES DOCUMENTADAS**  
**Temática Académica Central:** Sistema de Información Geográfica del Equipamiento Educativo Urbano de Villa Yapacaní (Provincia Ichilo, Santa Cruz, Bolivia).

---

## 1. RESUMEN EJECUTIVO DE LA INTERVENCIÓN

El presente documento certifica la subsanación técnica y documental controlada del proyecto SIG en respuesta al **Dictamen de Auditoría Técnica y Académica Independiente (10/11/2026)**. La intervención priorizó la veracidad científica, la transparencia metodológica y la exactitud matemática sobre cualquier simulación o afirmación publicitaria.

### Principales Subsanaciones Ejecutadas:
1. **Eliminación Total de Porcentajes Ficticios de Cobertura (92% y afines):**
   - Se removió cualquier afirmación de "cobertura peatonal del 92%" o "superior al 90%".
   - Los buffers de 300 m y 500 m se reclasificaron estrictamente como **áreas de influencia geométrica en línea recta** calculadas con Turf.js mediante aproximación esférica (fórmula de Haversine).
   - Se documentó que no se presenta un porcentaje al no contarse con un polígono urbano oficial delimitado y validado.
2. **Corrección de Terminología de Distancias:**
   - La etiqueta "Distancia Peatonal" fue sustituida unívocamente por **"Distancia en línea recta"**.
   - Se explicitó la velocidad matemática asumida de 4,8 km/h (80 m/min) para estimaciones temporales, aclarando que es un cálculo geométrico teórico que no analiza la red de calles ni obstáculos físicos.
3. **Eliminación de Referencias a Catastros Inexistentes y Precisión Submétrica:**
   - Se eliminaron las expresiones "catastro vial municipal", "registros catastrales municipales", "dirección catastral" y "precisión submétrica".
   - Se formalizó la fuente real: **"Red vial y nomenclatura de calles consultadas en OpenStreetMap"**.
   - Para las coordenadas se adoptó la definición rigurosa: *"Coordenadas geográficas WGS84 (EPSG:4326), almacenadas con siete decimales. La cantidad de decimales representa resolución de almacenamiento, no garantiza exactitud posicional submétrica."*
4. **Recálculo y Verificación del Centroide y Distancias:**
   - Se recalculó y verificó de forma independiente el centroide geométrico medio exacto de las 8 entidades: **Latitud: -17.4059882° S, Longitud: -63.8827349° O**, corrigiendo los valores preliminares desfasados (-17.40608°, -63.88276°).
   - Se verificó la distancia ortodrómica real entre EDU-001 (Martín Cárdenas) y EDU-003 (Simón Bolívar): **67,10 metros**, corrigiendo la cifra anterior de 85 metros.
5. **Diferenciación de Atributos Confirmados vs. Provisionales:**
   - Se mantuvieron los 8 nodos de OpenStreetMap como objetos cartográficos verificados.
   - Se separaron estrictamente los atributos confirmados en OSM (existencia del nodo, `osm_id`, nombre OSM, coordenadas WGS84) de los atributos pedagógicos y administrativos (dependencia fiscal/convenio/privada, niveles, turnos), clasificando estos últimos como **provisionales a la espera de corroboración oficial ante el Registro de Unidades Educativas (RUE)**.
   - Se documentó la ambigüedad entre EDU-002 (`Colegio Simon Bolivar I`, en Av. Circunvalación) y EDU-003 (`U.E. Simon Bolivar`, en Calle Suipacha), sin fusionarlos ni asumir turnos no respaldados.
   - Se respetó la denominación en OSM de EDU-005 (`U.E CRISTO REY Y CEA YAPACANI`) y EDU-006 (`Colegio Adventista`).
6. **Preservación y Aislamiento de Archivos Históricos de Salud:**
   - Los archivos de la temática descartada (`data/establecimientos_salud.geojson` y `docs/GUION_DEFENSA.md`) fueron trasladados a la carpeta `legacy/` con su correspondiente documentación histórica, garantizando que el sistema activo opere al 100% con equipamiento educativo.
7. **Alineación Documental Integral:**
   - Se actualizaron de manera coherente y simultánea: `src/index.html`, `data/unidades_educativas_yapacani.geojson`, `data/FICHA_TECNICA_DATOS.md`, `docs/INVESTIGACION_Y_SELECCION_TEMATICA.md`, `docs/GUION_DEFENSA_ORAL.md`, `README.md`, `docs/Informe_Academico_SIG_Yapacani.docx` y `docs/Informe_Academico_SIG_Yapacani.pdf`.

---

## 2. INVENTARIO DE ARCHIVOS DEL PROYECTO

| Archivo / Ruta | Tipo | Estado | Rol en el Proyecto |
|---|---|:---:|---|
| `src/index.html` | HTML5 / JS / Leaflet / Turf | Modificado y Verificado | Aplicación cliente SIG web interactiva |
| `data/unidades_educativas_yapacani.geojson` | GeoJSON (RFC 7946) | Modificado y Verificado | Dataset espacial académico de trabajo con 8 escuelas |
| `data/FICHA_TECNICA_DATOS.md` | Markdown | Modificado y Verificado | Catálogo técnico y trazabilidad de datos |
| `docs/INVESTIGACION_Y_SELECCION_TEMATICA.md` | Markdown | Modificado y Verificado | Matriz comparativa y diagnóstico territorial |
| `docs/GUION_DEFENSA_ORAL.md` | Markdown | Modificado y Verificado | Guion de exposición oral y banco de 10 preguntas |
| `docs/Informe_Academico_SIG_Yapacani.docx` | DOCX | Regenerado y Verificado | Informe académico formal de 24 secciones |
| `docs/Informe_Academico_SIG_Yapacani.pdf` | PDF | Regenerado y Verificado | Informe académico formal para impresión |
| `README.md` | Markdown | Modificado y Verificado | Guía general del repositorio |
| `ESTADO_PROYECTO.md` | Markdown | Creado | Informe oficial de estado y subsanación |
| `legacy/README.md` | Markdown | Creado | Explicación del archivo histórico de salud |
| `legacy/establecimientos_salud.geojson` | GeoJSON | Movido a Legacy | Dataset de salud de temática descartada |
| `legacy/GUION_DEFENSA_SALUD_LEGACY.md` | Markdown | Movido a Legacy | Guion preliminar de salud descartado |
| `backup_pre_subsanacion_20261110/` | Carpeta | Creado | Respaldo íntegro de seguridad previo |

---

## 3. LIMITACIONES TÉCNICAS RECONOCIDAS

Con honestidad académica, el equipo de desarrollo reconoce las siguientes limitaciones metodológicas:
1. **Modelado Puntual:** Las entidades están representadas como puntos cartográficos derivados de nodos OSM, no como polígonos perimetrales del predio escolar ni levantamientos de infraestructura interna.
2. **Cálculo de Distancias en Aproximación Esférica (Fórmula de Haversine):** La distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión. No modela la topología de la red vial, el estado de las vías, aceras ni canales de drenaje.
3. **Atributos Administrativos Provisionales:** La adscripción a sectores fiscal, de convenio o privado se basa en denominaciones y consultas de referencia, requiriendo validación administrativa ante la Dirección Distrital de Educación.
4. **Incertidumbre Posicional:** La resolución de almacenamiento a 7 decimales (~1 cm en el elipsoide) es una característica de codificación numérica y no equivale a precisión submétrica en terreno sin levantamiento geodésico formal.
