# SIG del Equipamiento Educativo Urbano de Villa Yapacaní

Proyecto de la materia **Sistemas de Información Geográfica (INF-442)**, Carrera de Ingeniería de Sistemas, UAGRM – Facultad Integral de Ichilo (FINI).

- **Integrantes:** Christian Huarachi Vega (223109622) y Juan Gabriel Garnica Caba (223109525)
- **Docente:** Ing. Mirko Rivera Rivera
- **Gestión:** 2026

## Ver el sistema

https://christianhuarachivega-ux.github.io/sig-educativo-yapacani/

## Qué hace

Es una aplicación web que muestra en un mapa 8 unidades educativas del área urbana de Villa Yapacaní y permite:

- Filtrar por tipo de administración (fiscal, convenio o privada) y buscar por nombre o calle.
- Ver la ficha de cada colegio al hacer clic en el mapa, en la lista o en la tabla de atributos.
- Dibujar áreas de influencia (buffers) de 300 m y 500 m.
- Calcular distancias en línea recta desde la U.E. Martín Cárdenas (EDU-001) a los demás colegios.
- Calcular el centroide y la caja envolvente (BBOX) del conjunto.
- Encontrar el colegio más cercano a un punto del mapa.

## Tecnologías

HTML5, CSS3 y JavaScript, con [Leaflet 1.9.4](https://leafletjs.com/) para el mapa y [Turf.js 6.5.0](https://turfjs.org/) para los cálculos espaciales. El mapa base es OpenStreetMap y el sistema de coordenadas es WGS84 (EPSG:4326).

## Estructura

```
index.html                                  redirige a src/index.html
src/index.html                              la aplicación (datos incluidos)
data/unidades_educativas_yapacani.geojson   los 8 colegios en GeoJSON
data/FICHA_TECNICA_DATOS.md                 descripción de los datos
```

## Cómo ejecutarlo en la computadora

Abrir la carpeta en VS Code y usar la extensión **Live Server** sobre `src/index.html`. Se necesita internet para cargar Leaflet, Turf.js y el mapa base.

## Sobre los datos

Las ubicaciones se tomaron de nodos de OpenStreetMap. El tipo de administración, los niveles y los turnos se asignaron según el nombre de cada colegio, por lo que son provisionales hasta verificarlos en el SIE del Ministerio de Educación. Las distancias y los buffers se calculan en línea recta, no por calles.
