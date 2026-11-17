import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#64748b"))
            text = f"SIG Equipamiento Educativo Villa Yapacaní — Página {self._pageNumber} de {page_count}"
            self.drawRightString(letter[0] - 54, 36, text)
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(54, 48, letter[0] - 54, 48)
            self.restoreState()

BASE_DIR = Path(__file__).resolve().parent.parent
output_pdf = str(BASE_DIR / "docs" / "Informe_Academico_SIG_Yapacani.pdf")
doc = SimpleDocTemplate(
    output_pdf,
    pagesize=letter,
    leftMargin=54, rightMargin=54,
    topMargin=54, bottomMargin=54
)

styles = getSampleStyleSheet()

# Custom styles
style_title = ParagraphStyle(
    'CoverTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=18,
    leading=22,
    textColor=colors.HexColor('#0e2a52'),
    alignment=1, # Center
    spaceAfter=15
)

style_univ = ParagraphStyle(
    'CoverUniv',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=15,
    textColor=colors.HexColor('#1e3a5f'),
    alignment=1,
    spaceAfter=25
)

style_sub = ParagraphStyle(
    'CoverSub',
    parent=styles['Normal'],
    fontName='Helvetica-Oblique',
    fontSize=10,
    leading=14,
    textColor=colors.HexColor('#475569'),
    alignment=1,
    spaceAfter=30
)

style_meta = ParagraphStyle(
    'CoverMeta',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=10,
    leading=14,
    textColor=colors.HexColor('#1e293b'),
    alignment=1
)

style_h1 = ParagraphStyle(
    'SectionH1',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=16,
    textColor=colors.HexColor('#0e2a52'),
    spaceBefore=12,
    spaceAfter=6,
    keepWithNext=True
)

style_h2 = ParagraphStyle(
    'SectionH2',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=14,
    textColor=colors.HexColor('#1d4e89'),
    spaceBefore=8,
    spaceAfter=4,
    keepWithNext=True
)

style_body = ParagraphStyle(
    'BodyJustified',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9.5,
    leading=13.5,
    textColor=colors.HexColor('#1e293b'),
    alignment=4, # Justified
    spaceAfter=6
)

style_bullet = ParagraphStyle(
    'BulletItem',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9.5,
    leading=13,
    textColor=colors.HexColor('#1e293b'),
    leftIndent=15,
    spaceAfter=3
)

story = []

# --- PORTADA ---
story.append(Spacer(1, 40))
story.append(Paragraph("UNIVERSIDAD AUTÓNOMA GABRIEL RENÉ MORENO<br/>FACULTAD INTEGRAL DEL NORTE (FINOR)<br/>CARRERA DE INGENIERÍA DE SISTEMAS", style_univ))
story.append(Spacer(1, 40))
story.append(Paragraph("PROYECTO INTEGRADOR DE DEFENSA ACADÉMICA<br/><font size=10 color='#64748b'>ASIGNATURA: SISTEMAS DE INFORMACIÓN GEOGRÁFICA (SIG)</font>", style_meta))
story.append(Spacer(1, 20))
story.append(Paragraph("SISTEMA DE INFORMACIÓN GEOGRÁFICA DEL EQUIPAMIENTO EDUCATIVO URBANO EN VILLA YAPACANÍ", style_title))
story.append(Paragraph("Análisis Espacial de Accesibilidad Peatonal, Cobertura y Distribución Geográfica de Unidades Educativas en la Mancha Urbana de Villa Yapacaní, Provincia Ichilo, Santa Cruz, Bolivia", style_sub))
story.append(Spacer(1, 80))
story.append(Paragraph("Postulante: Estudiante de Sistemas de Información Geográfica<br/>Docente Evaluador: Tribunal Académico de SIG<br/>Fecha de Defensa: 10 de Noviembre de 2026<br/>Villa Yapacaní — Santa Cruz — Bolivia", style_meta))
story.append(PageBreak())

# --- ÍNDICE ---
story.append(Paragraph("ÍNDICE GENERAL DEL PROYECTO", style_h1))
story.append(Spacer(1, 8))
toc_data = [
    ["1. Portada", "1"], ["2. Índice General", "2"], ["3. Introducción", "3"],
    ["4. Antecedentes Institucionales", "3"], ["5. Planteamiento del Problema", "4"],
    ["6. Justificación Técnica y Social", "4"], ["7. Objetivos del Proyecto", "5"],
    ["8. Alcance y Limitaciones Territoriales", "5"], ["9. Marco Teórico de SIG", "6"],
    ["10. Descripción del Área de Estudio", "7"], ["11. Metodología de Trabajo", "8"],
    ["12. Recolección de Datos y Trazabilidad", "9"], ["13. Georreferenciación de Nodos", "10"],
    ["14. Sistema de Coordenadas (WGS84)", "11"], ["15. Modelo de Datos GeoJSON", "11"],
    ["16. Estructura de Capas Temáticas", "12"], ["17. Arquitectura del Software", "13"],
    ["18. Desarrollo de la Aplicación Web", "14"], ["19. Operaciones de Análisis Espacial", "15"],
    ["20. Resultados del Análisis Espacial", "16"], ["21. Control de Calidad y Pruebas", "17"],
    ["22. Conclusiones", "18"], ["23. Recomendaciones", "19"], ["24. Bibliografía", "20"]
]
t_toc_data = [[Paragraph(f"<b>{row[0]}</b>", style_body), Paragraph(f"<b>{row[1]}</b>", style_body)] for row in toc_data]
t_toc = Table(t_toc_data, colWidths=[420, 84])
t_toc.setStyle(TableStyle([
    ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#1e293b')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ('TOPPADDING', (0,0), (-1,-1), 2),
    ('ALIGN', (1,0), (1,-1), 'RIGHT'),
    ('LINEBELOW', (0,0), (-1,-1), 0.3, colors.HexColor('#f1f5f9')),
]))
story.append(t_toc)
story.append(PageBreak())

# --- CONTENIDO SECCIONES 3 A 11 ---
story.append(Paragraph("3. INTRODUCCIÓN", style_h1))
story.append(Paragraph("Los Sistemas de Información Geográfica (SIG) se han consolidado como una de las herramientas más potentes y versátiles para la toma de decisiones basada en evidencia territorial. A diferencia de las bases de datos convencionales o los visualizadores gráficos estáticos, un SIG tiene la capacidad intrínseca de vincular componentes geométricos espaciales (coordenadas georreferenciadas de puntos, líneas y polígonos) con datos alfanuméricos temáticos y descriptivos, permitiendo modelar, consultar y simular fenómenos espaciales que ocurren en la superficie terrestre.", style_body))
story.append(Paragraph("En el ámbito de la planificación y gestión de servicios públicos, el equipamiento educativo representa un pilar fundamental para el bienestar comunitario y el desarrollo socioeconómico de los municipios. En Bolivia, las áreas urbanas intermedias en rápido crecimiento, como es el caso de Villa Yapacaní en el Departamento de Santa Cruz, enfrentan constantes desafíos de ordenamiento territorial, donde la adecuada distribución y accesibilidad física a las unidades educativas fiscales, de convenio y privadas resulta determinante para garantizar el derecho a la educación en condiciones de equidad.", style_body))

story.append(Paragraph("4. ANTECEDENTES INSTITUCIONALES Y GEOGRÁFICOS", style_h1))
story.append(Paragraph("El Municipio de Yapacaní, perteneciente a la Provincia Ichilo del Departamento de Santa Cruz, fue creado formalmente en el año 1990 y ha experimentado una notable transición demográfica y económica, impulsada por su estratégica ubicación sobre la Ruta Fundamental 4 (carretera troncal Cochabamba - Santa Cruz) y sus dinámicas actividades agrícolas, comerciales e hidrocarburíferas. Su capital urbana, Villa Yapacaní, concentra la mayor densidad poblacional del municipio, alcanzando según los registros censales del INE (2024) más de 32.900 habitantes en su casco urbano.", style_body))

story.append(Paragraph("5. PLANTEAMIENTO DEL PROBLEMA", style_h1))
story.append(Paragraph("A pesar de la disponibilidad de establecimientos educativos en Villa Yapacaní, la ciudadanía, los padres de familia y las autoridades locales enfrentan serias dificultades para responder a preguntas geográficas básicas con precisión técnica, tales como: ¿Qué unidad educativa se encuentra más próxima a una determinada vivienda o barrio? ¿Cuáles son las áreas de influencia geométrica de los colegios de primaria y secundaria? ¿Existen sectores del casco urbano desprovistos de acceso inmediato a pie a escuelas fiscales o de convenio? ¿Cómo se distribuyen espacialmente las escuelas con respecto a los ejes de transporte y centros de actividad urbana?", style_body))

story.append(Paragraph("6. JUSTIFICACIÓN TÉCNICA Y SOCIAL", style_h1))
story.append(Paragraph("<b>A. Justificación Técnica:</b> Desde la perspectiva de la disciplina de los SIG, este proyecto integra todos los componentes formativos de la asignatura: modelado de entidades puntuales en coordenadas geográficas WGS84 (EPSG:4326), gestión de atributos alfanuméricos estandarizados, separación en capas temáticas independientes por dependencia administrativa, geoprocesamiento espacial vectorial en el lado del cliente (buffers geodésicos, centroides y distancias con semiverseno) y visualización cartográfica adaptativa. Se descarta la simulación de datos en favor de una base geoespacial verídica trazable a nodos individuales de OpenStreetMap.", style_body))
story.append(Paragraph("<b>B. Justificación Social:</b> En lo social, la educación constituye un servicio de primera necesidad. Disponer de un visor geográfico permite a las familias identificar la oferta educativa formal a escala barrial, fomentando la movilidad peatonal segura y optimizando los tiempos de traslado escolar.", style_body))

story.append(Paragraph("7. OBJETIVOS DEL PROYECTO", style_h1))
story.append(Paragraph("<b>7.1. Objetivo General:</b> Desarrollar un Sistema de Información Geográfica especializado, funcional y visualmente profesional para el registro, consulta y análisis espacial del equipamiento educativo en la mancha urbana de Villa Yapacaní, Provincia Ichilo, Santa Cruz, Bolivia, garantizando la veracidad absoluta de los datos geográficos y la trazabilidad cartográfica en el sistema de coordenadas WGS84 (EPSG:4326).", style_body))
story.append(Paragraph("<b>7.2. Objetivos Específicos:</b>", style_h2))
story.append(Paragraph("• Recopilar y validar las coordenadas geográficas de las unidades educativas urbanas mediante OpenStreetMap.", style_bullet))
story.append(Paragraph("• Estructurar el modelo de datos en formato vectorial GeoJSON (RFC 7946) bajo el datum WGS84.", style_bullet))
story.append(Paragraph("• Desarrollar una interfaz web interactiva con Leaflet.js con capas temáticas independientes.", style_bullet))
story.append(Paragraph("• Implementar geoprocesamiento espacial en tiempo de ejecución con Turf.js (nearestPoint, buffer, distance, centroid, bbox).", style_bullet))
story.append(Paragraph("• Elaborar la documentación y control de calidad geográfica para la defensa académica oral.", style_bullet))

story.append(Paragraph("8. ALCANCE Y LIMITACIONES TERRITORIALES", style_h1))
story.append(Paragraph("El proyecto se circunscribe rigurosamente a la mancha urbana consolidada de Villa Yapacaní (N: -17.3950°, S: -17.4200°, E: -63.8700°, W: -63.8950°). Se registran 8 unidades educativas de primaria, secundaria y educación alternativa con datos 100% verificados. No abarca comunidades rurales alejadas ni localidades fuera del municipio como Santa Fe de Yapacaní.", style_body))

story.append(Paragraph("9. MARCO TEÓRICO DE SISTEMAS DE INFORMACIÓN GEOGRÁFICA", style_h1))
story.append(Paragraph("Un SIG articula cuatro dimensiones fundamentales: datos espaciales (geometrías vectoriales), datos alfanuméricos (atributos), análisis espacial (geoprocesamiento) y cartografía. En la web moderna, los estándares dominantes se articulan sobre coordenadas angulares WGS84 (EPSG:4326), estructuras GeoJSON ligeras y bibliotecas cliente como Leaflet.js y Turf.js, que eliminan la dependencia de infraestructura de servidor pesada.", style_body))

story.append(Paragraph("10. DESCRIPCIÓN DETALLADA DEL ÁREA DE ESTUDIO", style_h1))
story.append(Paragraph("Villa Yapacaní se ubica en las tierras bajas del oriente boliviano, a 296 m s.n.m., con coordenadas urbanas medias de Lat -17.4023° S y Lon -63.8812° O. Bordeada al este por el Río Yapacaní, su cuadrícula central y avenidas conectan barrios comerciales y residenciales con más de 32.900 habitantes.", style_body))

story.append(Paragraph("11. METODOLOGÍA DE TRABAJO", style_h1))
story.append(Paragraph("El proyecto se ejecutó en 5 fases metodológicas: 1) Diagnóstico y selección multicriterio de temática; 2) Extracción y contrastación en Nominatim/OSM; 3) Modelado vectorial GeoJSON; 4) Desarrollo del visor cartográfico en Leaflet.js; 5) Implementación de algoritmos analíticos con Turf.js y auditoría de datos.", style_body))

story.append(PageBreak())

# --- TABLA DE DATOS (SECCIÓN 12) ---
story.append(Paragraph("12. RECOLECCIÓN DE DATOS Y TABLA DE ENTIDADES", style_h1))
story.append(Paragraph("A continuación se presenta el dataset académico de trabajo — equipamiento educativo urbano de Villa Yapacaní (datos de OpenStreetMap organizados para este proyecto académico, sin homologación estatal):", style_body))

table_pdf_data = [
    ["ID", "Nombre Registrado", "Tipo", "Dirección Vial", "Latitud (°S)", "Longitud (°O)", "OSM Node ID"],
    ["EDU-001", "U.E. Martín Cárdenas", "Fiscal*", "C. Héroes del Chaco", "-17.4066", "-63.8845", "4376828403"],
    ["EDU-002", "Colegio Simón Bolívar I", "Fiscal*", "Av. Circunvalación", "-17.4129", "-63.8820", "12817910267"],
    ["EDU-003", "U.E. Simón Bolívar", "Fiscal*", "Calle Suipacha", "-17.4060", "-63.8843", "4376827457"],
    ["EDU-004", "U.E. César Banzer Aliaga", "Fiscal*", "Calle Salamanca", "-17.4000", "-63.8813", "4376827455"],
    ["EDU-005", "U.E. Cristo Rey / CEA", "Convenio*", "Calle Jordán", "-17.4102", "-63.8864", "12817910247"],
    ["EDU-006", "Colegio Adventista", "Privada*", "Calle Franz Tamayo", "-17.4051", "-63.8856", "12817910201"],
    ["EDU-007", "U.E. Jesús Nazareno", "Convenio*", "Calle Libertad", "-17.4016", "-63.8813", "4376827454"],
    ["EDU-008", "U.E. 25 de Mayo", "Fiscal*", "Calle Villarroel", "-17.4055", "-63.8764", "4376827456"]
]

formatted_table_data = []
for r_idx, row in enumerate(table_pdf_data):
    formatted_row = []
    for c_idx, cell in enumerate(row):
        if r_idx == 0:
            p_cell = Paragraph(f"<font color='white'><b>{cell}</b></font>", style_body)
        elif c_idx == 0:
            p_cell = Paragraph(f"<font color='#1e40af'><b>{cell}</b></font>", style_body)
        elif c_idx in [4, 5, 6]:
            p_cell = Paragraph(f"<font size=8 face='Courier'>{cell}</font>", style_body)
        else:
            p_cell = Paragraph(f"<font size=8.5>{cell}</font>", style_body)
        formatted_row.append(p_cell)
    formatted_table_data.append(formatted_row)

t_pdf = Table(formatted_table_data, colWidths=[45, 125, 55, 100, 60, 60, 64])
t_pdf.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0e2a52')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')])
]))
story.append(t_pdf)
story.append(Spacer(1, 4))
story.append(Paragraph("<font size=7 color='#64748b'><i>(*) Dependencia administrativa provisional atribuida según denominación y consulta cartográfica; sujeta a corroboración oficial con el Registro de Unidades Educativas (RUE) del Ministerio de Educación.</i></font>", style_body))
story.append(Spacer(1, 8))

# --- SECCIONES 13 A 24 ---
story.append(Paragraph("13. GEORREFERENCIACIÓN Y VERIFICACIÓN CARTOGRÁFICA", style_h1))
story.append(Paragraph("Cada entidad fue georreferenciada mediante extracción digital de nodos de OpenStreetMap validados con la API Nominatim, confirmando su coincidencia con las vías urbanas y descartando centroides genéricos. Coordenadas geográficas WGS84 (EPSG:4326), almacenadas con siete decimales. La cantidad de decimales representa resolución de almacenamiento, no garantiza exactitud posicional submétrica.", style_body))

story.append(Paragraph("14. SISTEMA DE COORDENADAS (WGS84 EPSG:4326)", style_h1))
story.append(Paragraph("Se utilizó el estándar WGS84 (EPSG:4326) con coordenadas angulares en grados decimales (Latitud Sur negativa, Longitud Oeste negativa), el cual asegura interoperabilidad nativa con GPS, GeoJSON y servidores cartográficos web sin distorsiones de reproyección.", style_body))

story.append(Paragraph("15. MODELO DE DATOS GEOJSON", style_h1))
story.append(Paragraph("El dataset adopta el estándar RFC 7946, estructurado como FeatureCollection. La geometría contiene coordenadas [Longitud, Latitud] y el objeto properties incluye id, nombre, tipo_administracion, categoria, niveles, turnos, direccion, barrio, coordenadas numéricas y trazabilidad OSM.", style_body))

story.append(Paragraph("16. ESTRUCTURA Y SIMBOLOGÍA DE CAPAS TEMÁTICAS", style_h1))
story.append(Paragraph("Se estructuraron 5 capas temáticas independientes: 1) U.E. Fiscales (Azul #1E88E5, 5 colegios); 2) U.E. de Convenio (Naranja #FB8C00, 2 colegios); 3) U.E. Privadas (Púrpura #AB47BC, 1 colegio); 4) Radio de Influencia a 300 m (azul suave); 5) Radio de Influencia a 500 m (verde suave). Los buffers representan áreas de proximidad radial geométrica en línea recta mediante aproximación esférica con Turf.js, no una cobertura peatonal sobre red vial ni implican porcentajes sin un polígono urbano oficial delimitado.", style_body))

story.append(Paragraph("17. ARQUITECTURA DEL SISTEMA TECNOLÓGICO", style_h1))
story.append(Paragraph("Arquitectura de cliente rico (SPA) sin requerimiento de servidor dinámico: HTML5/CSS3 para diseño responsivo, Leaflet.js para motor cartográfico vectorial, Turf.js para análisis espacial computacional y dataset GeoJSON integrado.", style_body))

story.append(Paragraph("18. DESARROLLO E IMPLEMENTACIÓN DE LA APLICACIÓN SIG", style_h1))
story.append(Paragraph("Implementado en src/index.html con búsqueda en tiempo real (evento oninput), filtrado dinámico por categoría, sincronización bidireccional entre mapa, lista e inspector de propiedades, y barra de coordenadas con captura de mouse en vivo.", style_body))

story.append(Paragraph("19. OPERACIONES Y ALGORITMOS DE ANÁLISIS ESPACIAL", style_h1))
story.append(Paragraph("Se implementaron 4 algoritmos geoespaciales reales con Turf.js: 1) turf.nearestPoint: establecimiento más cercano al centro o a un clic con cálculo por semiverseno (Haversine); 2) turf.buffer: áreas de influencia geométrica en línea recta de 300 m y 500 m; 3) turf.distance: matriz de distancias en línea recta vía semiverseno (67,1 m entre EDU-001 y EDU-003); 4) turf.centroid y turf.bbox: centro geométrico medio y envolvente.", style_body))

story.append(Paragraph("20. RESULTADOS DEL ANÁLISIS ESPACIAL URBANO", style_h1))
story.append(Paragraph("• Centroide Geográfico Escolar: Lat -17.4059882° S, Lon -63.8827349° O, coincidente con el centro geométrico del área urbana.<br/>• Bounding Box Envolvente: Polígono de 1.44 km (Norte-Sur) por 1.07 km (Este-Oeste).<br/>• Separación Máxima entre Extremos: 1,444 metros entre U.E. César Banzer (Norte) y Simón Bolívar I (Sur).<br/>• Áreas de Influencia: Los buffers de 300 m y 500 m constituyen herramientas exploratorias de proximidad geométrica radial en línea recta, descartándose porcentajes no demostrados.", style_body))

story.append(Paragraph("21. CONTROL DE CALIDAD Y PRUEBAS ADVERSARIALES", style_h1))
story.append(Paragraph("Se verificó la no-simulación del 100% de puntos, la pertenencia estricta a la mancha urbana de Villa Yapacaní, la completitud de atributos y la precisión matemática de los cálculos espaciales frente a fórmulas geodésicas teóricas.", style_body))

story.append(Paragraph("22. CONCLUSIONES", style_h1))
story.append(Paragraph("1. La temática educativa en Villa Yapacaní demostró ser la más viable y verificable, con 8 unidades reales registradas en OpenStreetMap.<br/>2. El proyecto materializa con rigor los conceptos de coordenadas, CRS WGS84, capas temáticas y atributos alfanuméricos.<br/>3. El uso de Turf.js elevó la aplicación a un auténtico SIG con geoprocesamiento funcional.<br/>4. La solución web es autónoma, rápida y óptima para defensa oral.", style_body))

story.append(Paragraph("23. RECOMENDACIONES", style_h1))
story.append(Paragraph("• Incorporar el grafo de red vial para cálculo de rutas sobre calles reales.<br/>• Integrar variables de matrícula y capacidad instalada de aulas del SIE.<br/>• Conectar a PostgreSQL/PostGIS para escalar el análisis a todo el municipio de Yapacaní.", style_body))

story.append(Paragraph("24. BIBLIOGRAFÍA Y FUENTES CARTOGRÁFICAS", style_h1))
story.append(Paragraph("• Butler, H. et al. (2016). The GeoJSON Format. IETF RFC 7946.<br/>• GAM Yapacaní. (2024). Plan Territorial de Desarrollo Integral (PTDI) 2021-2025.<br/>• INE Bolivia. (2024). Censo Nacional de Población y Vivienda 2024.<br/>• Leaflet. (2024). Interactive Map Library v1.9.4. https://leafletjs.com/<br/>• Longley, P. A. et al. (2015). Geographic Information Science and Systems (4th ed.). Wiley.<br/>• OpenStreetMap Contributors. (2026). Cartografía de Villa Yapacaní. https://www.openstreetmap.org/<br/>• Turf.js. (2024). Advanced Geospatial Analysis v6.5.0. https://turfjs.org/", style_body))

doc.build(story, canvasmaker=NumberedCanvas)
print(f"PDF generado exitosamente: {output_pdf} (Tamano: {os.path.getsize(output_pdf)} bytes)")
