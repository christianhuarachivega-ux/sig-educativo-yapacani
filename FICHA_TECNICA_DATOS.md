# 📋 FICHA TÉCNICA Y CATÁLOGO DE DATOS GEOGRÁFICOS
## SIG del Equipamiento Educativo Urbano de Villa Yapacaní, Santa Cruz, Bolivia

**Fecha de levantamiento y verificación:** 10 de noviembre de 2026  
**Sistema de Referencia Espacial:** WGS84 — EPSG:4326 (Geográficas, Grados Decimales)  
**Resolución de almacenamiento:** Coordenadas geográficas WGS84 (EPSG:4326), almacenadas con siete decimales. La cantidad de decimales representa resolución de almacenamiento, no garantiza exactitud posicional submétrica.  
**Fuente cartográfica:** Red vial y nomenclatura de calles consultadas en OpenStreetMap.  
**Área de Cobertura:** Mancha urbana de Villa Yapacaní, Municipio de Yapacaní, Provincia Ichilo, Santa Cruz, Bolivia  
**Delimitación Bounding Box (BBOX) del Equipamiento Educativo:**
- Límite Norte: -17.3999602° S (U.E. César Banzer Aliaga)
- Límite Sur: -17.4129310° S (Colegio Simón Bolívar I)
- Límite Este: -63.8763545° O (U.E. 25 de Mayo)
- Límite Oeste: -63.8864185° O (U.E. Cristo Rey y CEA Yapacaní)
**Centroide Medio Exacto:**
- Latitud: -17.4059882° S
- Longitud: -63.8827349° O

---

## 1. CONTROL DE CALIDAD Y CRITERIOS METODOLÓGICOS

En estricto cumplimiento del principio de **veracidad, exactitud y no simulación**:
1. **Verificación individual en OpenStreetMap:** Cada una de las 8 entidades cuenta con un nodo individual registrado y comprobable en la base de datos de OpenStreetMap (`osm_id`).
2. **Existencia real de objetos cartográficos:** Ningún punto fue inventado. Cada entidad posee un identificador numérico de nodo en OSM y una vía de acceso registrada en la red vial consultada en OpenStreetMap.
3. **Pertenencia al área urbana:** Se contrastó la ubicación de cada coordenada dentro del área urbana consolidada de Villa Yapacaní. Todas las unidades educativas caen dentro de la malla urbana.
4. **Diferenciación estricta de atributos:**
   - **Atributos confirmados en OSM:** Existencia del nodo, identificador unívoco (`osm_id`), denominación registrada en la etiqueta `name`, y coordenadas geográficas.
   - **Atributos provisionales (sujetos a verificación oficial en el SIE / Dirección Distrital de Educación):** Tipo de administración/dependencia (fiscal, privada, de convenio), niveles educativos atendidos y turnos de funcionamiento. No se atribuye a OpenStreetMap información que sus nodos no contienen.
5. **Reconocimiento explícito de incertidumbre:** No se asume una cifra universal de error posicional ni se asegura exactitud submétrica sin un levantamiento geodésico de campo con GNSS diferencial. La cantidad de decimales (7 decimales) responde exclusivamente a la resolución de almacenamiento del formato GeoJSON.

---

## 2. TABLA DE ATRIBUTOS, TRAZABILIDAD Y ESTADO DE VERIFICACIÓN
### DATASET ACADÉMICO DE TRABAJO — EQUIPAMIENTO EDUCATIVO URBANO DE VILLA YAPACANÍ
*Nota de procedencia:* Los datos cartográficos se recopilaron de OpenStreetMap y el dataset fue organizado para este proyecto académico. No constituye un conjunto homologado o certificado estatalmente.

| ID | Nombre en Sistema | Nombre Registrado en OSM | Dependencia Administrativa | Niveles Educativos | Turnos | Dirección Vial (Red OSM) | Latitud (°S) | Longitud (°O) | OSM Node ID | Estado Espacial | Estado Atributos |
|---|---|---|---|---|---|---|---|---|---|:---:|:---:|
| **EDU-001** | U.E. Martín Cárdenas | U.E. Martin Cardenas | Fiscal | Primaria / Secundaria | Mañana / Tarde | Calle Héroes del Chaco | -17.4066276 | -63.8845063 | node/4376828403 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-002** | Colegio Simón Bolívar I | Colegio Simon Bolivar I | Fiscal | Secundaria | Tarde | Av. Circunvalación | -17.4129310 | -63.8820375 | node/12817910267 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-003** | U.E. Simón Bolívar | U.E. Simon Bolivar | Fiscal | Primaria | Mañana | Calle Suipacha | -17.4060437 | -63.8843468 | node/4376827457 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-004** | U.E. César Banzer Aliaga | UE Cesar Banzer Aliaga | Fiscal | Primaria / Secundaria | Mañana / Tarde | Calle Salamanca | -17.3999602 | -63.8813011 | node/4376827455 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-005** | U.E. Cristo Rey y CEA Yapacaní | U.E CRISTO REY Y CEA YAPACANI | Convenio | Primaria / Sec. / CEA | Mañana / Tarde / Noche | Calle Jordán | -17.4101666 | -63.8864185 | node/12817910247 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-006** | Colegio Adventista | Colegio Adventista | Privada | Inicial / Prim. / Sec. | Mañana | Calle Franz Tamayo | -17.4050986 | -63.8856066 | node/12817910201 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-007** | U.E. Colegio Jesús Nazareno | U.E. Colegio Jesus Nazareno | Convenio | Primaria / Secundaria | Mañana / Tarde | Calle Libertad | -17.4015653 | -63.8813082 | node/4376827454 | ✅ Confirmado OSM | Provisional (verificar en SIE) |
| **EDU-008** | U.E. 25 de Mayo | U.E. 25 de Mayo | Fiscal | Primaria / Secundaria | Mañana / Tarde | Calle Villarroel | -17.4055125 | -63.8763545 | node/4376827456 | ✅ Confirmado OSM | Provisional (verificar en SIE) |

### Observaciones de Análisis Espacial Individual:
- **EDU-001 (U.E. Martín Cárdenas):** Situada sobre Calle Héroes del Chaco. Dista **67,1 metros en línea recta** del nodo EDU-003 (U.E. Simón Bolívar). La relación física o predial exacta entre ambos requiere relevamiento de campo.
- **EDU-002 y EDU-003 (Ambigüedad Simón Bolívar):** En OpenStreetMap existen dos nodos con denominación afín: el nodo 12817910267 (`Colegio Simon Bolivar I`, en Av. Circunvalación, sector sur) y el nodo 4376827457 (`U.E. Simon Bolivar`, en Calle Suipacha, sector centro). Se conservan ambos como entidades cartográficas independientes en OSM, registrando que su eventual correspondencia institucional o separación por niveles/turnos es una hipótesis de trabajo sujeta a verificación oficial ante la Dirección Distrital de Educación.
- **EDU-005 (Cristo Rey y CEA Yapacaní):** El nodo OSM agrupa ambas denominaciones (`U.E CRISTO REY Y CEA YAPACANI`) sobre Calle Jordán, reflejando el uso compartido de la infraestructura escolar entre educación regular y alternativa.
- **EDU-006 (Colegio Adventista):** En OSM está registrado estrictamente como `Colegio Adventista` sobre Calle Franz Tamayo. No se le añaden sufijos ni turnos que no consten en la fuente cartográfica.

---

## 3. CLASIFICACIÓN POR CAPAS TEMÁTICAS

### Capa 1: Unidades Educativas Fiscales (5 establecimientos)
- Simbología: Marcador azul circular con icono escolar.
- Clasificación provisional de establecimientos de gestión estatal pública.
- Distribución: Cuadrantes Norte (César Banzer), Centro (Martín Cárdenas, Simón Bolívar), Este (25 de Mayo) y Sur (Simón Bolívar I).

### Capa 2: Unidades Educativas de Convenio (2 establecimientos)
- Simbología: Marcador naranja circular con icono de graduación.
- Clasificación provisional de instituciones con orientación eclesial/comunitaria.
- Distribución: Centro-Norte (Jesús Nazareno) y Sudoeste (Cristo Rey / CEA Yapacaní).

### Capa 3: Unidades Educativas Privadas (1 establecimiento)
- Simbología: Marcador púrpura circular con icono académico.
- Clasificación provisional de gestión privada confesional.
- Distribución: Centro urbano (Colegio Adventista).

### Capas Analíticas: Áreas de Influencia Geométrica en Línea Recta (Buffers)
- **Buffer 300 metros:** Área de amortiguamiento radial calculada mediante aproximación esférica con `turf.buffer()`. Distancia geométrica de referencia (~4 minutos teóricos a 4,8 km/h en línea recta).
- **Buffer 500 metros:** Área de amortiguamiento radial calculada mediante aproximación esférica con `turf.buffer()`. Distancia geométrica de referencia (~7 minutos teóricos a 4,8 km/h en línea recta).
- **Nota Metodológica Crítica:** La distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión. Los buffers representan áreas de influencia geométricas teóricas en línea recta (aproximación esférica) para exploración de proximidad; no representan cobertura peatonal efectiva sobre la red vial ni se afirma un porcentaje de cobertura al no disponerse de un polígono urbano oficial delimitado.

---

## 4. REGISTROS DESCARTADOS TRAS CONTROL DE CALIDAD

| Entidad Analizada | Ubicación Encontrada | Motivo de Descarte |
|---|---|---|
| **Colegio Santa Cruz** | Lat: -17.3948, Lon: -63.8240 | **Descartado:** Pertenece a la localidad vecina de Santa Fe de Yapacaní (Municipio de San Carlos), a más de 6 km al este de la mancha urbana de Villa Yapacaní. |
| **U.E. Santa Cruz (way)** | Lat: -17.3949, Lon: -63.8239 | **Descartado:** Mismo predio en Santa Fe de Yapacaní, fuera de la delimitación territorial del proyecto. |
| **Hospitales y Farmacias** | Varios | **Archivados en histórico/legacy:** La temática de salud fue descartada en la fase diagnóstica por insuficiencia de nodos verificados en el área urbana (solo 2 nodos) y para preservar la especialización unitemática del proyecto. Los archivos correspondientes fueron trasladados a la carpeta `legacy/`. |
| **Mercados Municipales** | Varios | **Descartados:** Solo se identificaron 3 mercados urbanos verificados en OSM, no alcanzando el mínimo metodológico de 5 puntos independientes. |

---

## 5. CONCLUSIÓN DEL CONTROL DE CALIDAD
El conjunto de 8 entidades de equipamiento educativo de Villa Yapacaní cumple con:
- **Existencia cartográfica:** Cada nodo existe en el registro geoespacial global de OpenStreetMap.
- **Homogeneidad temática:** Todas las entidades corresponden a equipamiento educativo.
- **Rango metodológico:** 8 puntos reales (dentro del rango solicitado de 5 a 10 puntos).
- **Transparencia académica:** Se diferencian los atributos espaciales confirmados de los atributos institucionales y administrativos pendientes de corroboración oficial.
