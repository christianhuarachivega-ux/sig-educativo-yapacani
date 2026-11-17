# 🎓 GUION MAESTRO DE DEFENSA ACADÉMICA Y BANCO DE PREGUNTAS
## Proyecto: Sistema de Información Geográfica del Equipamiento Educativo Urbano en Villa Yapacaní
**Asignatura:** Sistemas de Información Geográfica (SIG)  
**Fecha:** 10 de Noviembre de 2026  
**Duración Sugerida de Exposición:** 5 a 7 minutos  
**Entorno de Demostración:** `src/index.html` (Navegador Web)

---

## I. GUION DE EXPOSICIÓN ORAL (5 A 7 MINUTOS)

### 1. Apertura y Planteamiento (1 minuto)
> *"Buenos días, estimado docente y miembros del tribunal evaluador. Mi nombre es [Tu Nombre] y tengo el agrado de presentar la defensa de mi proyecto de Sistemas de Información Geográfica, titulado:*
>
> **'Sistema de Información Geográfica del Equipamiento Educativo Urbano en Villa Yapacaní, Provincia Ichilo, Santa Cruz, Bolivia'**.
>
> *El propósito de este proyecto es implementar un SIG web interactivo para visualizar, consultar y analizar espacialmente las entidades del equipamiento educativo ubicadas en la mancha urbana de Villa Yapacaní.*
>
> *El sistema no es una imagen estática ni un mapa con marcadores decorativos: es un verdadero SIG que gestiona geometrías vectoriales puntuales, atributos alfanuméricos, coordenadas geográficas WGS84, capas temáticas y algoritmos de análisis espacial computacional en tiempo real."*

---

### 2. Marco Cartográfico y Veracidad de Datos (1.5 minutos)
> *"El pilar metodológico central de este proyecto es la **honestidad técnica, la veracidad y la no simulación**. No se inventaron coordenadas, nombres de calles, dependencias ni porcentajes decorativos.*
>
> *El área de estudio corresponde al área urbana de Villa Yapacaní. A través de OpenStreetMap y su API Nominatim, se comprobaron **8 registros cartográficos de equipamiento escolar**, cada uno respaldado por su identificador de nodo en OpenStreetMap (`osm_id`), su denominación registrada en la etiqueta `name`, y sus coordenadas geográficas en el sistema **WGS84 (EPSG:4326)**.*
>
> *Es crucial destacar un principio de rigor científico: el sistema separa claramente los datos espaciales confirmados en OSM de los atributos pedagógicos y administrativos (dependencia fiscal/convenio/privada, turnos y niveles), los cuales se manejan con carácter provisional a la espera de una corroboración distrital ante el RUE. Asimismo, reconocemos que el almacenamiento con siete decimales representa resolución digital y no exactitud posicional submétrica sin comprobación geodésica de campo."*

**[→ ACCIÓN EN PANTALLA]:**
1. Mostrar el encabezado del sistema con el código `EPSG:4326 (WGS84)` y el contador de `8 Unidades Educativas`.
2. Mover el cursor sobre el mapa para mostrar cómo la barra inferior actualiza las coordenadas de Latitud y Longitud en tiempo real.

---

### 3. Demostración de Capas Temáticas y Consultas (1.5 minutos)
> *"La información está estructurada en **capas temáticas independientes** basadas en la clasificación provisional de dependencia administrativa:*
> - *Capa Azul: 5 Unidades Educativas Fiscales (Martín Cárdenas, Colegio Simón Bolívar I, U.E. Simón Bolívar, César Banzer Aliaga y 25 de Mayo).*
> - *Capa Naranja: 2 Unidades Educativas de Convenio (Cristo Rey / CEA Yapacaní y Jesús Nazareno).*
> - *Capa Púrpura: 1 Unidad Educativa Privada (Colegio Adventista).*
>
> *El usuario puede activar o desactivar cada capa independientemente, aplicar filtros por tipo y realizar búsquedas alfanuméricas dinámicas."*

**[→ ACCIÓN EN PANTALLA]:**
1. Desmarcar la casilla de "U.E. Fiscales" y mostrar cómo se ocultan sus marcadores; volver a activarla.
2. Escribir *"Banzer"* en el buscador del panel izquierdo para filtrar la lista y el mapa.
3. Hacer clic sobre la **U.E. Martín Cárdenas**: el mapa se centra, se abre el popup y en el panel derecho se despliega la **Ficha Técnica** con el nodo OSM #4376828403, calle Héroes del Chaco, coordenadas en WGS84, estado de atributos provisionales y observaciones espaciales.
4. Pasar a la pestaña **"Atributos"** para mostrar la tabla alfanumérica sincronizada bidireccionalmente con el mapa.

---

### 4. Demostración del Análisis Espacial con Turf.js (2 minutos)
> *"El núcleo analítico del SIG reside en su **motor de geoprocesamiento vectorial en el cliente**, desarrollado con Turf.js. Se han implementado cinco operaciones espaciales computacionales:*
>
> **1. Establecimiento Más Cercano al Centro del Visor:** *A partir de las coordenadas del centro de la pantalla, la función `turf.nearestPoint` calcula la distancia ortodrómica mínima e identifica el colegio más próximo."*

**[→ ACCIÓN]:**
Hacer clic en *"Escuela Más Cercana al Centro Urbano"*: el sistema traza una línea de conexión geodésica, reporta la distancia en línea recta y el tiempo matemático estimado a velocidad asumida de 4,8 km/h.

> **2. Consulta Interactiva por Clic:** *"Al hacer clic en cualquier punto del plano urbano, el sistema calcula la distancia en línea recta al colegio más próximo y reporta una estimación temporal teórica, aclarando expresamente que es un cálculo geométrico referencial y no un ruteo por calles."*

**[→ ACCIÓN]:**
Activar *"Medir Distancia desde un Clic en el Mapa"*, hacer clic sobre una manzana urbana y mostrar los resultados dinámicos.

> **3. Áreas de Influencia Geométrica (Buffers de 300 m y 500 m):** *"Mediante `turf.buffer`, generamos áreas de amortiguamiento radiales basadas en aproximación esférica. Un radio de 300 m representa la influencia inmediata (~4 min teóricos) y 500 m la influencia media (~7 min teóricos). El sistema las presenta con total honestidad como áreas de influencia en línea recta para exploración de proximidad, sin afirmar porcentajes ficticios de cobertura peatonal."*

**[→ ACCIÓN]:**
Hacer clic en *"Generar Áreas de Influencia"*: se visualizan los polígonos concéntricos azules (300 m) y verdes (500 m) alrededor de cada colegio.

> **4. Matriz de Distancias en Línea Recta:** *"Calcula la distancia ortodrómica exacta mediante la fórmula del semiverseno (Haversine) desde la U.E. Martín Cárdenas hacia todas las demás escuelas, reportando por ejemplo los 67,1 metros que la separan del nodo Simón Bolívar en Calle Suipacha."*

**[→ ACCIÓN]:**
Hacer clic en *"Calcular Matriz de Distancias en Línea Recta"* y mostrar las interconexiones trazadas.

> **5. Distribución Espacial, Centroide y Bounding Box:** *"Con `turf.centroid` y `turf.bbox`, el sistema calcula el centro geométrico medio exacto de la red escolar (Lat -17.4059882° S, Lon -63.8827349° O), ubicado en las inmediaciones del centro histórico, y determina el rectángulo envolvente con una separación norte-sur máxima de 1.444 metros."*

**[→ ACCIÓN]:**
Hacer clic en *"Centroide y Bounding Box"*: el mapa se enfoca en el centroide amarillo y dibuja el marco envolvente BBOX.

---

### 5. Cierre y Conclusiones (30 segundos)
> *"En conclusión, este proyecto demuestra cómo las tecnologías cartográficas abiertas y las librerías de geoprocesamiento permiten construir un SIG riguroso, funcional y honesto. Se han priorizado la consistencia matemática y la trazabilidad de los datos por encima de afirmaciones infladas.*
>
> *Quedo a disposición del tribunal para responder a cualquier pregunta técnica. Muchas gracias."*

---
---

## II. BANCO DE PREGUNTAS TÉCNICAS Y RESPUESTAS

### Pregunta 1: ¿Por qué este proyecto es un verdadero SIG y no simplemente un mapa web con marcadores?
**Respuesta Técnica:**
> *"Un visor cartográfico simple únicamente despliega gráficos estáticos sobre una imagen base. Este proyecto es un verdadero SIG porque integra los cuatro componentes formales de la disciplina:*
> 1. *Estructura formal de datos geográficos vectoriales bajo el estándar abierto GeoJSON (IETF RFC 7946).*
> 2. *Vinculación relacional indisoluble entre geometrías espaciales (coordenadas X, Y) y una tabla de atributos alfanuméricos estandarizados.*
> 3. *Sistema de referencia de coordenadas formalmente documentado (WGS84 EPSG:4326).*
> 4. *Capacidad activa de geoprocesamiento y análisis espacial en tiempo de ejecución: el sistema no lee distancias prefijadas en texto, sino que ejecuta algoritmos matemáticos con Turf.js para calcular distancias ortodrómicas por semiverseno, generar áreas de influencia geométrica (buffers), calcular centroides medios y resolver problemas de proximidad espacial (nearestPoint)."*

---

### Pregunta 2: ¿Qué sistema de referencia de coordenadas utilizó y por qué WGS84 EPSG:4326?
**Respuesta Técnica:**
> *"Utilicé el sistema geográfico **WGS84 con código EPSG:4326**. La razón técnica principal es la arquitectura web del proyecto: la especificación internacional de GeoJSON (RFC 7946) exige que las geometrías se almacenen en coordenadas geográficas WGS84 en grados decimales (longitud, latitud).*
>
> *Para visualización en pantalla, Leaflet proyecta estas coordenadas en Web Mercator (EPSG:3857). La distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión."*

---

### Pregunta 3: ¿Qué precisión tienen las coordenadas y cómo se verificaron?
**Respuesta Técnica:**
> *"Las coordenadas proceden de nodos individuales de OpenStreetMap y están almacenadas con siete decimales en WGS84. Es fundamental aclarar con rigor académico que la cantidad de decimales representa resolución de almacenamiento digital (aproximadamente 1 cm en el elipsoide), pero **no garantiza exactitud posicional submétrica en el terreno**, ya que las coordenadas en OSM son levantadas por colaboradores voluntarios o derivadas de ortofotos satelitales con márgenes de error variables.*
>
> *No inventamos una cifra arbitraria de error posicional: documentamos esa incertidumbre. La verificación consistió en contrastar individualmente la existencia del nodo en OSM vía Nominatim, comprobar su coherencia con la red vial y verificar que se ubique dentro de la mancha urbana de Villa Yapacaní."*

---

### Pregunta 4: ¿Qué observaciones existen sobre la identidad de los puntos EDU-002 y EDU-003 (Simón Bolívar)?
**Respuesta Técnica:**
> *"En OpenStreetMap se encontraron dos nodos con denominaciones similares: el nodo 12817910267 (`Colegio Simon Bolivar I`, en Av. Circunvalación, zona sur) y el nodo 4376827457 (`U.E. Simon Bolivar`, en Calle Suipacha, zona centro).*
>
> *Mantuvimos ambos como entidades cartográficas separadas por su procedencia en OSM, pero documentamos con honestidad que la relación institucional exacta entre ambos (si se trata de sedes distintas, turnos diferenciados o registros independientes) es una hipótesis provisional que requiere validación documental ante el RUE de la Dirección Distrital de Educación. No fusionamos los puntos ni inventamos atributos sin respaldo oficial."*

---

### Pregunta 5: ¿Cuál es la distancia real entre EDU-001 (Martín Cárdenas) y EDU-003 (Simón Bolívar)?
**Respuesta Técnica:**
> *"El cálculo geodésico exacto mediante la fórmula del semiverseno entre las coordenadas de EDU-001 (-17.4066276, -63.8845063) y EDU-003 (-17.4060437, -63.8843468) arroja **67,10 metros en línea recta**.*
>
> *Anteriormente figuraba una anotación preliminar no verificada de aproximadamente 85 m, la cual fue auditada y rectificada con el cálculo geodésico exacto (67,10 metros en línea recta), unificando la cifra en la base de datos GeoJSON, en el visor interactivo y en la documentación técnica del proyecto.*

---

### Pregunta 6: ¿Por qué los buffers no se presentan como 'porcentaje de cobertura peatonal'?
**Respuesta Técnica:**
> *"Presentar un porcentaje de cobertura (como un 92%) sin contar con un polígono urbano oficial delimitado, validado y con un procedimiento geométrico reproducible de intersección de áreas sería académicamente deshonesto.*
>
> *Por ello, subsanamos esa deficiencia: los buffers de 300 m y 500 m se definen estrictamente como **áreas de influencia geométricas en línea recta** mediante aproximación esférica. Sirven como herramienta exploratoria de proximidad espacial. Para hablar de cobertura peatonal real se requeriría un análisis de redes (Network Analysis) sobre el grafo vial completo considerando aceras, canales y sentidos de circulación, además de un polígono urbano oficial del municipio."*

---

### Pregunta 7: ¿Qué fórmula matemática se utiliza para medir distancias y qué velocidad se asume para los tiempos?
**Respuesta Técnica:**
> *"Para la distancia en línea recta se utiliza la **Fórmula del Semiverseno (Haversine)** implementada en `turf.distance`, calculando la distancia ortodrómica sobre una esfera de radio medio terrestre (R ≈ 6.371.008,8 metros):*
>
> $$a = \sin^2\left(\frac{\Delta \phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\left(\frac{\Delta \lambda}{2}\right)$$
> $$d = 2R \cdot \arctan2\left(\sqrt{a}, \sqrt{1-a}\right)$$
>
> *Para las estimaciones temporales, se asume expresamente una **velocidad de caminata teórica constante de 4,8 km/h (80 metros por minuto)**. El sistema aclara inequívocamente al usuario que es una estimación matemática referencial en línea recta y no una ruta calculada sobre calles ni una medida de accesibilidad real."*

---

### Pregunta 8: ¿Cuáles son las coordenadas exactas del centroide geográfico y cómo se calcula?
**Respuesta Técnica:**
> *"El centroide geométrico medio se calcula con `turf.centroid`, promediando aritméticamente las latitudes y longitudes de las 8 entidades:*
>
> $$\text{Lat}_{\text{centroide}} = \frac{1}{8}\sum_{i=1}^8 \text{Lat}_i = -17.4059882^\circ\text{ S}$$
> $$\text{Lon}_{\text{centroide}} = \frac{1}{8}\sum_{i=1}^8 \text{Lon}_i = -63.8827349^\circ\text{ O}$$
>
> *Este punto matemático se sitúa en el centro urbano consolidado de Villa Yapacaní. Su utilidad radica en medir el centro de gravedad del equipamiento respecto a las zonas de expansión urbana futura."*

---

### Pregunta 9: ¿Qué limitaciones técnicas reconoce abiertamente en este proyecto?
**Respuesta Técnica:**
> *"Con absoluta transparencia académica reconozco cuatro limitaciones principales:*
> 1. *Modelado puntual vs. poligonal: Las escuelas están representadas por puntos cartográficos asociados a los nodos OSM, no por polígonos perimetrales del predio escolar completo.*
> 2. *Distancia en línea recta vs. red vial: La distancia entre dos coordenadas se calcula mediante la fórmula de Haversine implementada por Turf.js, que estima la distancia de gran círculo sobre una aproximación esférica de la Tierra. Este cálculo no representa un recorrido por calles ni un cálculo geodésico elipsoidal de alta precisión. No modela intersecciones ni barreras físicas.*
> 3. *Atributos provisionales: Los datos de niveles, turnos y dependencia administrativa proceden de consultas referenciales y no de una certificación formal del RUE.*
> 4. *Incertidumbre posicional: La resolución de almacenamiento a 7 decimales no equivale a precisión submétrica en terreno sin levantamiento geodésico formal."*

---

### Pregunta 10: ¿Qué ocurrió con los archivos y la temática previa de salud?
**Respuesta Técnica:**
> *"Durante la fase exploratoria preliminar se analizó la temática de establecimientos de salud. Sin embargo, al auditar los datos se evidenció que en el área urbana de Villa Yapacaní solo existían dos nodos comprobados en OSM (un hospital y una farmacia), siendo inviable alcanzar el rango mínimo de 5 entidades sin inventar datos o traer centros de salud de municipios vecinos.*
>
> *Por tanto, esa temática fue **oficialmente descartada** y sus archivos preliminares fueron trasladados a la carpeta `legacy/` para preservar la trazabilidad histórica del proyecto, consolidando como temática única y definitiva el equipamiento educativo urbano."*
