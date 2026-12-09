# Ficha técnica de los datos

Datos de las unidades educativas usadas en el SIG del equipamiento educativo urbano de Villa Yapacaní (INF-442).

- **Archivo:** `unidades_educativas_yapacani.geojson` (también incluido dentro de `src/index.html`)
- **Formato:** GeoJSON (RFC 7946), una capa de puntos
- **Sistema de coordenadas:** WGS84, EPSG:4326 (grados decimales, 7 decimales)
- **Fuente:** nodos de OpenStreetMap, revisados el 10 de noviembre de 2026
- **Cantidad:** 8 unidades educativas (5 fiscales, 2 de convenio, 1 privada)

## Registros

| ID | Nombre | Tipo | Niveles | Turnos | Calle de referencia | Latitud | Longitud | Nodo OSM |
|---|---|---|---|---|---|---|---|---|
| EDU-001 | U.E. Martín Cárdenas | Fiscal | Primaria / Secundaria | Mañana y Tarde | Calle Héroes del Chaco | -17.4066276 | -63.8845063 | 4376828403 |
| EDU-002 | Colegio Simón Bolívar I | Fiscal | Secundaria | Tarde | Avenida Circunvalación | -17.4129310 | -63.8820375 | 12817910267 |
| EDU-003 | U.E. Simón Bolívar | Fiscal | Primaria | Mañana | Calle Suipacha | -17.4060437 | -63.8843468 | 4376827457 |
| EDU-004 | U.E. César Banzer Aliaga | Fiscal | Primaria / Secundaria | Mañana y Tarde | Calle Salamanca | -17.3999602 | -63.8813011 | 4376827455 |
| EDU-005 | U.E. Cristo Rey y CEA Yapacaní | Convenio | Primaria / Secundaria / Alternativa (CEA) | Mañana, Tarde y Noche | Calle Jordán | -17.4101666 | -63.8864185 | 12817910247 |
| EDU-006 | Colegio Adventista | Privado | Inicial / Primaria / Secundaria | Mañana | Calle Franz Tamayo | -17.4050986 | -63.8856066 | 12817910201 |
| EDU-007 | U.E. Colegio Jesús Nazareno | Convenio | Primaria / Secundaria | Mañana y Tarde | Calle Libertad | -17.4015653 | -63.8813082 | 4376827454 |
| EDU-008 | U.E. 25 de Mayo | Fiscal | Primaria / Secundaria | Mañana y Tarde | Calle Villarroel | -17.4055125 | -63.8763545 | 4376827456 |

## Campos principales

| Campo | Descripción |
|---|---|
| id | Identificador del colegio (EDU-001 a EDU-008); une la geometría con los atributos |
| nombre / nombre_osm | Nombre usado en el sistema y nombre tal como figura en OSM |
| tipo_administracion | fiscal, convenio o privado |
| niveles / turnos | Niveles y turnos de funcionamiento |
| direccion / barrio_zona | Calle y barrio de referencia |
| latitud / longitud | Coordenadas WGS84 |
| osm_tipo / osm_id | Tipo e identificador del nodo en OpenStreetMap |

## Observaciones

- Las coordenadas vienen de OpenStreetMap; no se hizo levantamiento en campo.
- El tipo de administración, los niveles y los turnos se asignaron según el nombre de cada colegio y son provisionales hasta confirmarlos en el SIE del Ministerio de Educación o en la Dirección Distrital de Educación.
- EDU-002 (Colegio Simón Bolívar I) y EDU-003 (U.E. Simón Bolívar) son dos puntos distintos en OSM; se mantuvieron separados.
