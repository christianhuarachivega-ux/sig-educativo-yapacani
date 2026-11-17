# 📊 INFORME DE INVESTIGACIÓN Y SELECCIÓN TEMÁTICA
## Proyecto Integrador de Sistemas de Información Geográfica — Villa Yapacaní, Santa Cruz, Bolivia

**Fecha de Evaluación:** 10 de Noviembre de 2026  
**Marco Geográfico:** Área urbana de Villa Yapacaní, Provincia Ichilo, Santa Cruz, Bolivia  
**Modalidad:** Proyecto Académico Independiente  

---

## 1. INTRODUCCIÓN Y PRINCIPIO DE NO-SIMULACIÓN

En el marco de la asignatura de Sistemas de Información Geográfica, la selección temática se fundamentó en el principio de **veracidad cartográfica y no simulación**:
- No asumir como válidas hipótesis previas sin contrastarlas con datos espaciales reales y verificables en el terreno de estudio.
- Prohibición estricta de inventar coordenadas, nombres de vías, turnos o establecimientos ficticios para completar el rango solicitado de 5 a 10 entidades.
- Regla de decisión metodológica:
  > *"Si una temática no permite recopilar entre 5 y 10 entidades geográficas reales y verificables dentro de la mancha urbana de Villa Yapacaní, dicha temática queda descartada."*

---

## 2. DIAGNÓSTICO DE DISPONIBILIDAD DE DATOS EN VILLA YAPACANÍ

Se ejecutaron consultas de extracción espacial a través de la API oficial **Nominatim de OpenStreetMap (OSM)**, contrastando con la red vial y nomenclatura de OpenStreetMap y cartografía base abierta.

Hallazgos empíricos por temática:

| Temática Investigada | Puntos con OSM Node ID en Área Urbana | Entidades Descartadas | Diagnóstico de Viabilidad Real |
|---|:---:|---|---|
| **A. Transporte Público** (Paradas, Rutas) | **2 paradas** (`highway=bus_stop`) | La mayoría de las paradas de mototaxis son informales y carecen de coordenadas mapeadas. | ❌ **INVIABLE:** No alcanza el mínimo de 5 puntos reales sin inventar paradas. |
| **B. Mercados Municipales** (Abasto y Comercio) | **3 mercados** (`amenity=marketplace`) | Mercado 1ro de Abril, Mercado 2 de Febrero y Mercado Patujú. El Mercado Central está en Santa Fe (otro municipio). | ❌ **INVIABLE:** Solo 3 puntos en el área urbana; insuficiente. |
| **C. Servicios de Salud** (Hospitales y Centros) | **2 nodos** (1 Hospital 1er Nivel, 1 Farmacia) | Centros de salud secundarios no están georreferenciados; el C.S. Santa Fe está a 6 km en el Municipio de San Carlos. | ❌ **INVIABLE COMO TEMÁTICA ÚNICA:** No alcanza 5 puntos urbanos sin simular o estimar calles. Archivo trasladado a carpeta `legacy/`. |
| **D. Servicios Públicos Mixtos** (Alcaldía, Plazas) | **4 puntos** (Alcaldía, Plaza, 2 Iglesias) | Temática heterogénea; mezclar hospitales, plazas y canchas carece de coherencia analítica y metodológica. | ❌ **DESCARTADO:** Viola el principio de especialización temática coherente. |
| **E. Equipamiento Educativo** (Colegios y Escuelas) | **8 Nodos Educativos** (`amenity=school`) | Se identificó además el Colegio Santa Cruz, descartado por pertenecer al municipio vecino de San Carlos (Santa Fe). | ✅ **PLENAMENTE VIABLE:** 8 entidades con nodos individuales en OpenStreetMap dentro del casco urbano. |
| **F. Red Vial y Puntos de Inundación** | **0 puntos verificados** | No existen capas públicas vectoriales oficiales accesibles en el tiempo disponible. | ❌ **INVIABLE:** Carencia de fuentes vectoriales fiables. |

---

## 3. MATRIZ MULTICRITERIO COMPARATIVA (EVALUACIÓN SOBRE 100 PUNTOS)

| Criterio de Evaluación | Ponderación |
|---|:---:|
| 1. Facilidad y certeza de obtener datos reales verificables | 20 pts |
| 2. Viabilidad técnica de ejecución completa | 20 pts |
| 3. Valor académico conceptual en la materia de SIG | 20 pts |
| 4. Facilidad y contundencia de demostración ante el tribunal | 15 pts |
| 5. Pertinencia y solidez de las operaciones de análisis espacial | 15 pts |
| 6. Rigor y honestidad técnica del informe académico | 10 pts |
| **TOTAL MÁXIMO** | **100 pts** |

### Puntuaciones por Propuesta:

| Propuesta Evaluada | Datos (20) | Viab. (20) | Acad. (20) | Demo (15) | Análisis (15) | Informe (10) | **TOTAL (100)** | Posición |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **PROPUESTA E: Equipamiento Educativo Urbano** | **20** | **20** | **19** | **15** | **15** | **10** | **99 pts** | 🥇 **SELECCIONADA** |
| **PROPUESTA C: Servicios de Salud** | 9 | 14 | 16 | 12 | 12 | 7 | **70 pts** | 2do Lugar (Descartada) |
| **PROPUESTA B: Mercados y Abasto** | 8 | 15 | 13 | 11 | 10 | 7 | **64 pts** | 3er Lugar (Descartada) |
| **PROPUESTA D: Servicios Públicos Mixtos** | 9 | 12 | 11 | 10 | 9 | 6 | **57 pts** | 4to Lugar (Descartada) |
| **PROPUESTA A: Transporte Urbano** | 5 | 10 | 12 | 8 | 10 | 5 | **50 pts** | 5to Lugar (Descartada) |
| **PROPUESTA F: Zonas de Riesgo / Vías** | 2 | 5 | 14 | 6 | 8 | 4 | **39 pts** | 6to Lugar (Descartada) |

---

## 4. JUSTIFICACIÓN DE LA TEMÁTICA SELECCIONADA

La **PROPUESTA E: SIG del Equipamiento Educativo Urbano de Villa Yapacaní** fue seleccionada por las siguientes razones:

1. **Veracidad y Trazabilidad:** Posee **8 entidades geográficas reales** (dentro del rango requerido de 5 a 10) con identificador de nodo en OpenStreetMap (`node/4376828403`, `node/12817910267`, `node/4376827457`, `node/4376827455`, `node/12817910247`, `node/12817910201`, `node/4376827454`, `node/4376827456`), vías de acceso consultadas en OpenStreetMap y coordenadas geográficas en EPSG:4326.
2. **Delimitación urbana:** Las 8 entidades se ubican dentro del área urbana de Villa Yapacaní. Se descartaron puntos de municipios vecinos (Colegio Santa Cruz en San Carlos).
3. **Especialización temática:** Unidad temática centrada en infraestructura educativa formal.
4. **Capas temáticas:** Organización en tres grupos administrativos reconocidos por la legislación boliviana (Fiscales, Convenio y Privadas), diferenciando que la pertenencia institucional es un atributo atribuido provisionalmente sujeto a validación con el RUE distrital.
5. **Operaciones de análisis espacial:**
   - Identificación de la unidad más cercana a un punto de referencia (`turf.nearestPoint`).
   - Medición interactiva de distancias en línea recta mediante clic en el mapa (`turf.distance`).
   - Delimitación de áreas de influencia geométrica en línea recta a 300 m y 500 m (`turf.buffer`), aclarando que la distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión.
   - Cálculo del centroide geométrico medio (Lat -17.4059882° S, Lon -63.8827349° O) y rectángulo envolvente (`turf.centroid` y `turf.bbox`).
6. **Arquitectura reproducible:** Aplicación web cliente-servidor mínima (Leaflet.js + Turf.js) autónoma, sin dependencias propietarias ni simulación estática de datos.

---

## 5. CONCLUSIÓN
Se ratifica como temática única, oficial y definitiva:
**"SISTEMA DE INFORMACIÓN GEOGRÁFICA DEL EQUIPAMIENTO EDUCATIVO URBANO EN VILLA YAPACANÍ"**
como base exclusiva para el desarrollo del software, el dataset GeoJSON, los informes académicos y el guion de defensa oral.
