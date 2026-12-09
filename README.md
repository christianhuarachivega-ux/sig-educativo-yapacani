# 🎓 SIG del Equipamiento Educativo Urbano de Villa Yapacaní
## Sistema de Información Geográfica del Equipamiento Educativo Urbano
**Área de Estudio:** Área Urbana de Villa Yapacaní, Provincia Ichilo, Departamento de Santa Cruz, Bolivia  
**Sistema de Referencia de Coordenadas:** WGS84 — EPSG:4326 (Geográficas, Grados Decimales)  
**Resolución de Almacenamiento:** 7 decimales en WGS84 (resolución de almacenamiento digital, no garantiza exactitud posicional submétrica sin levantamiento geodésico de campo)  
**Fecha:** 10 de Noviembre de 2026  
**Materia:** Sistemas de Información Geográfica (SIG)  

---

## 📌 1. DESCRIPCIÓN GENERAL DEL PROYECTO
Este proyecto académico consiste en un **Sistema de Información Geográfica web** para la visualización, consulta y análisis espacial de **8 entidades de equipamiento educativo** registradas en el área urbana de Villa Yapacaní.

A diferencia de un mapa estático convencional, el sistema implementa un entorno de geoprocesamiento en el lado del cliente capaz de calcular proximidades espaciales, áreas de influencia geométrica en línea recta (buffers geodésicos a 300 m y 500 m), matrices de distancias ortodrómicas y distribución espacial (centroide medio y bounding box envolvente) del equipamiento educativo.

---

## 🔍 2. PRINCIPIOS METODOLÓGICOS Y RIGOR CARTOGRÁFICO
En estricto cumplimiento del principio de **veracidad cartográfica y no-simulación**:
- **0% de datos inventados:** No se inventaron establecimientos, nombres de vías ni coordenadas.
- **Trazabilidad a OpenStreetMap:** Cada una de las 8 entidades cuenta con su identificador de nodo en OpenStreetMap (`osm_id`), denominación registrada en OSM y coordenadas geográficas.
- **Diferenciación de atributos:** Se separan los datos espaciales confirmados en OSM de los atributos administrativos (dependencia fiscal/convenio/privada, turnos y niveles), los cuales tienen carácter provisional a la espera de verificación oficial en el SIE del Ministerio de Educación y la Dirección Distrital de Educación.
- **Red vial y nomenclatura:** Consultadas en OpenStreetMap. No se emplean catastros municipales inexistentes o no disponibles.
- **Delimitación urbana:** Todas las coordenadas se ubican dentro del casco urbano consolidado de Villa Yapacaní. Se descartaron puntos de municipios aledaños (como el Colegio Santa Cruz en San Carlos).
- **Temática unificada y especializada:** Enfoque exclusivo en equipamiento educativo urbano.

---

## 🏫 3. DATASET ACADÉMICO DE TRABAJO — EQUIPAMIENTO EDUCATIVO URBANO DE VILLA YAPACANÍ (WGS84 EPSG:4326)

*Nota de procedencia:* Los datos cartográficos se recopilaron de OpenStreetMap y el dataset fue organizado para este proyecto académico. No constituye un conjunto homologado, certificado ni emitido por una institución estatal.

| ID | Nombre en Sistema | Nombre en OSM | Dependencia | Vía de Acceso (OSM) | Latitud (°S) | Longitud (°O) | OSM Node ID | Estado Espacial |
|---|---|---|---|---|---|---|---|:---:|
| **EDU-001** | U.E. Martín Cárdenas | U.E. Martin Cardenas | Fiscal* | Calle Héroes del Chaco | -17.4066276 | -63.8845063 | node/4376828403 | ✅ Confirmado |
| **EDU-002** | Colegio Simón Bolívar I | Colegio Simon Bolivar I | Fiscal* | Av. Circunvalación | -17.4129310 | -63.8820375 | node/12817910267 | ✅ Confirmado |
| **EDU-003** | U.E. Simón Bolívar | U.E. Simon Bolivar | Fiscal* | Calle Suipacha | -17.4060437 | -63.8843468 | node/4376827457 | ✅ Confirmado |
| **EDU-004** | U.E. César Banzer Aliaga | UE Cesar Banzer Aliaga | Fiscal* | Calle Salamanca | -17.3999602 | -63.8813011 | node/4376827455 | ✅ Confirmado |
| **EDU-005** | U.E. Cristo Rey y CEA Yapacaní | U.E CRISTO REY Y CEA YAPACANI | Convenio* | Calle Jordán | -17.4101666 | -63.8864185 | node/12817910247 | ✅ Confirmado |
| **EDU-006** | Colegio Adventista | Colegio Adventista | Privada* | Calle Franz Tamayo | -17.4050986 | -63.8856066 | node/12817910201 | ✅ Confirmado |
| **EDU-007** | U.E. Colegio Jesús Nazareno | U.E. Colegio Jesus Nazareno | Convenio* | Calle Libertad | -17.4015653 | -63.8813082 | node/4376827454 | ✅ Confirmado |
| **EDU-008** | U.E. 25 de Mayo | U.E. 25 de Mayo | Fiscal* | Calle Villarroel | -17.4055125 | -63.8763545 | node/4376827456 | ✅ Confirmado |

*\* Dependencia administrativa provisional atribuida según denominación local, sujeta a verificación oficial en el Sistema de Información Educativa (SIE) del Ministerio de Educación y la Dirección Distrital de Educación de Yapacaní.*

---

## 🗂️ 4. ESTRUCTURA DE CAPAS TEMÁTICAS
1. **Capa 1: U.E. Fiscales (Azul #1E88E5):** 5 entidades clasificadas provisionalmente en gestión pública estatal.
2. **Capa 2: U.E. de Convenio (Naranja #FB8C00):** 2 entidades con orientación eclesial/comunitaria.
3. **Capa 3: U.E. Privadas (Púrpura #AB47BC):** 1 entidad de gestión privada confesional.
4. **Capa 4: Radio de Influencia a 300 m (Azul semitransparente):** Área de influencia geométrica en línea recta (~4 minutos teóricos a velocidad asumida de 4,8 km/h).
5. **Capa 5: Radio de Influencia a 500 m (Verde semitransparente):** Área de influencia geométrica en línea recta (~7 minutos teóricos a velocidad asumida de 4,8 km/h).

*Nota sobre Buffers y Distancias:* La distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión. Los buffers son herramientas exploratorias de proximidad espacial en línea recta (aproximación esférica); no representan rutas peatonales efectivas sobre la red de calles ni se afirman porcentajes de cobertura al carecer de un polígono urbano oficial delimitado.

---

## ⚡ 5. OPERACIONES DE ANÁLISIS ESPACIAL IMPLEMENTADAS (TURF.JS)
- **1. Punto Más Cercano (`turf.nearestPoint`):** Identifica el establecimiento educativo más próximo al centro del visor o coordenada seleccionada, trazando la línea geodésica.
- **2. Medición Interactiva por Clic:** Permite hacer clic en cualquier punto del mapa para calcular la distancia en línea recta al colegio más próximo y una estimación temporal matemática referencial (asumiendo 4,8 km/h constante en línea recta).
- **3. Áreas de Influencia Geométrica (`turf.buffer`):** Genera polígonos radiales mediante aproximación esférica a 300 m y 500 m.
- **4. Matriz de Distancias en Línea Recta (`turf.distance`):** Calcula distancias de gran círculo interescolares mediante la fórmula de Haversine (aproximación esférica).
- **5. Distribución Espacial y Centroide (`turf.centroid` y `turf.bbox`):** Calcula el centro geométrico medio de la red escolar (Lat **-17.4059882° S**, Lon **-63.8827349° O**) y el Bounding Box envolvente con un eje de separación máxima norte-sur de 1.444 metros.

---

## 💻 6. ARQUITECTURA TECNOLÓGICA Y CÓMO EJECUTAR
- **Frontend Autónomo:** HTML5 + CSS3 Flexbox (interfaz ergonómica de tres paneles estilo GIS profesional).
- **Librería Cartográfica:** Leaflet.js v1.9.4.
- **Motor de Geoprocesamiento:** Turf.js v6.5.0.
- **Formato de Datos:** GeoJSON (IETF RFC 7946).
- **Capa Base Cartográfica:** OpenStreetMap Standard Tiles.

### Instrucciones de Ejecución:
1. Abra el archivo `src/index.html` con cualquier navegador web moderno (Chrome, Firefox, Edge).
2. **No requiere instalación de software ni servidor web activo.** Funciona de manera 100% autónoma en el cliente.

---

## 📁 7. ESTRUCTURA DEL PROYECTO
```
sig-educativo-yapacani/
├── src/
│   └── index.html                           ← Aplicación SIG web interactiva funcional
├── data/
│   ├── unidades_educativas_yapacani.geojson ← Dataset GeoJSON académico de trabajo con 8 escuelas
│   └── FICHA_TECNICA_DATOS.md               ← Catálogo y control de calidad cartográfica
├── docs/
│   ├── Informe_Academico_SIG_Yapacani.docx  ← Informe académico formal en formato Word
│   ├── Informe_Academico_SIG_Yapacani.pdf   ← Informe académico formal en formato PDF
│   ├── INVESTIGACION_Y_SELECCION_TEMATICA.md← Diagnóstico comparativo multicriterio
│   └── GUION_DEFENSA_ORAL.md                ← Guion de defensa oral y banco de preguntas
├── legacy/                                  ← Archivos históricos de temática descartada
│   ├── README.md                            ← Documentación de archivo histórico
│   ├── establecimientos_salud.geojson       ← Dataset preliminar de salud descartado
│   └── GUION_DEFENSA_SALUD_LEGACY.md        ← Guion preliminar de salud descartado
├── scripts/
│   ├── build_academic_report.py             ← Generador del informe académico DOCX
│   └── build_academic_pdf.py                ← Generador del informe académico PDF
└── README.md                                ← Documentación general del repositorio
```

---

## 🏆 8. ENTREGABLES ACADÉMICOS
1. **Aplicación Web SIG:** [`src/index.html`](src/index.html)
2. **Dataset Geográfico:** [`data/unidades_educativas_yapacani.geojson`](data/unidades_educativas_yapacani.geojson)
3. **Informe Académico (DOCX):** [`docs/Informe_Academico_SIG_Yapacani.docx`](docs/Informe_Academico_SIG_Yapacani.docx)
4. **Informe Académico (PDF):** [`docs/Informe_Academico_SIG_Yapacani.pdf`](docs/Informe_Academico_SIG_Yapacani.pdf)
5. **Guion de Exposición Oral:** [`docs/GUION_DEFENSA_ORAL.md`](docs/GUION_DEFENSA_ORAL.md)
6. **Ficha Técnica y Catálogo:** [`data/FICHA_TECNICA_DATOS.md`](data/FICHA_TECNICA_DATOS.md)
7. **Selección Temática:** [`docs/INVESTIGACION_Y_SELECCION_TEMATICA.md`](docs/INVESTIGACION_Y_SELECCION_TEMATICA.md)
