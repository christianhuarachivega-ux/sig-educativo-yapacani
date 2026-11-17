import json
import math
import re
import os
import subprocess

def run_tests():
    results = []

    def check(name, condition, expected, real):
        status = "PASS" if condition else "FAIL"
        results.append({
            "test": name,
            "expected": expected,
            "real": real,
            "status": status
        })
        print(f"[{status}] {name}")
        if not condition:
            print(f"       Expected: {expected}")
            print(f"       Real:     {real}")

    # 1. Archivo GeoJSON académico existe y es JSON válido
    geojson_path = "data/unidades_educativas_yapacani.geojson"
    try:
        with open(geojson_path, "r", encoding="utf-8") as f:
            gj = json.load(f)
        check("1. GeoJSON válido y parseable", True, "JSON válido", "Carga exitosa")
    except Exception as e:
        check("1. GeoJSON válido y parseable", False, "JSON válido", f"Error: {e}")
        return results

    # 2. Total de features = 8
    features = gj.get("features", [])
    check("2. Conteo de entidades escolares", len(features) == 8, "8 features", f"{len(features)} features")

    # 3. Tipos y capas temáticas
    tipos = [f["properties"]["tipo_administracion"] for f in features]
    fiscal_count = tipos.count("fiscal")
    convenio_count = tipos.count("convenio")
    privado_count = tipos.count("privado")
    check("3. Capas temáticas (5 Fiscal, 2 Convenio, 1 Privado)",
          (fiscal_count == 5 and convenio_count == 2 and privado_count == 1),
          "5 fiscal, 2 convenio, 1 privado",
          f"{fiscal_count} fiscal, {convenio_count} convenio, {privado_count} privado")

    # 4. Coordenadas y delimitación urbana
    lats = [f["geometry"]["coordinates"][1] for f in features]
    lons = [f["geometry"]["coordinates"][0] for f in features]
    in_bbox = all(-17.430 <= lat <= -17.390 for lat in lats) and all(-63.895 <= lon <= -63.870 for lon in lons)
    check("4. Pertenencia estricta a mancha urbana", in_bbox,
          "Todas las coordenadas dentro del rango urbano [-17.430 a -17.390, -63.895 a -63.870]",
          f"Lats: [{min(lats):.4f}, {max(lats):.4f}], Lons: [{min(lons):.4f}, {max(lons):.4f}]")

    # 5. Cálculo exacto del Centroide
    c_lat = sum(lats) / len(lats)
    c_lon = sum(lons) / len(lons)
    check("5. Centroide geométrico medio exacto",
          abs(c_lat - (-17.4059882)) < 1e-6 and abs(c_lon - (-63.8827349)) < 1e-6,
          "Lat: -17.4059882, Lon: -63.8827349",
          f"Lat: {c_lat:.7f}, Lon: {c_lon:.7f}")

    # 6. BBOX Envolvente
    bbox_expected = [-63.8864185, -17.4129310, -63.8763545, -17.3999602]
    bbox_real = [min(lons), min(lats), max(lons), max(lats)]
    bbox_match = all(abs(e - r) < 1e-6 for e, r in zip(bbox_expected, bbox_real))
    check("6. Bounding Box envolvente", bbox_match,
          str(bbox_expected), str(bbox_real))

    # 7. Haversine distance EDU-001 a EDU-003
    def haversine(c1, c2):
        R = 6371008.8
        phi1, phi2 = math.radians(c1[1]), math.radians(c2[1])
        dphi = math.radians(c2[1] - c1[1])
        dlam = math.radians(c2[0] - c1[0])
        a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlam/2)**2
        return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    p1 = features[0]["geometry"]["coordinates"] # EDU-001
    p3 = features[2]["geometry"]["coordinates"] # EDU-003
    d1_3 = haversine(p1, p3)
    check("7. Distancia real EDU-001 a EDU-003",
          abs(d1_3 - 67.10) < 0.2,
          "67.10 metros (±0.2 m)",
          f"{d1_3:.2f} metros")

    # 8. Verificación de index.html: no "92%", no "peatonal del", no "Distancia Peatonal"
    with open("src/index.html", "r", encoding="utf-8") as f:
        html_code = f.read()

    has_92 = "92%" in html_code or "92 %" in html_code
    has_peatonal_del = "peatonal del" in html_code.lower()
    has_dist_peatonal = "distancia peatonal" in html_code.lower()
    check("8. Ausencia de porcentaje ficticio del 92%", not has_92, "Sin mención de 92%", f"Encontrado: {has_92}")
    check("9. Ausencia de afirmación de cobertura peatonal", not has_peatonal_del, "Sin 'peatonal del'", f"Encontrado: {has_peatonal_del}")
    check("10. Sustitución de etiqueta 'Distancia Peatonal'", not has_dist_peatonal, "Sin 'Distancia Peatonal'", f"Encontrado: {has_dist_peatonal}")

    # 11. Presencia de 'Distancia en línea recta'
    has_linea_recta = "distancia en línea recta" in html_code.lower()
    check("11. Presencia de etiqueta 'Distancia en línea recta'", has_linea_recta, "Etiqueta presente", f"Presente: {has_linea_recta}")

    # 12. Velocidad asumida explícita de 4,8 km/h
    has_speed = "4,8 km/h" in html_code or "4.8 km/h" in html_code
    check("12. Velocidad asumida explícita (4,8 km/h)", has_speed, "Mención explícita de velocidad 4,8 km/h", f"Presente: {has_speed}")

    # 13. [CORRECCIÓN D-03] Sintaxis JavaScript en index.html SIN crear archivos temporales (vía stdin)
    script_match = re.search(r"<script>([\s\S]*?)</script>", html_code)
    if script_match:
        js_code = script_match.group(1)
        mock_header = """
        const L = {
            map: () => ({ on: () => {}, setView: () => {}, flyTo: () => {}, getCenter: () => ({lat: -17.406, lng: -63.8825}), getZoom: () => 15, hasLayer: () => false, addLayer: () => {}, removeLayer: () => {} }),
            tileLayer: () => ({ addTo: () => {} }),
            layerGroup: () => ({ addTo: () => ({ addLayer: () => {}, clearLayers: () => {} }), clearLayers: () => {}, addLayer: () => {} }),
            divIcon: () => ({}),
            marker: () => ({ bindPopup: () => ({ addTo: () => {} }), addTo: () => {} }),
            circleMarker: () => ({ bindPopup: () => ({ addTo: () => {} }), addTo: () => {} }),
            polyline: () => ({ addTo: () => {} }),
            polygon: () => ({ bindTooltip: () => {} }),
            rectangle: () => ({ bindTooltip: () => ({ addTo: () => {} }) })
        };
        const turf = {
            point: (c, p) => ({ type: 'Feature', geometry: { type: 'Point', coordinates: c }, properties: p || {} }),
            featureCollection: (f) => ({ type: 'FeatureCollection', features: f }),
            nearestPoint: () => ({ properties: { id: 'EDU-001', nombre: 'Test', categoria: 'Test' }, geometry: { coordinates: [-63.88, -17.40] } }),
            distance: () => 100,
            buffer: () => ({ geometry: { coordinates: [[[-63.88, -17.40], [-63.88, -17.41]]] } }),
            centroid: () => ({ geometry: { coordinates: [-63.8827349, -17.4059882] } }),
            bbox: () => [-63.8864, -17.4129, -63.8763, -17.3999]
        };
        const document = {
            getElementById: () => ({ textContent: '', innerHTML: '', style: {}, classList: { toggle: () => {}, add: () => {}, remove: () => {} }, scrollIntoView: () => {} }),
            querySelectorAll: () => [],
            createElement: () => ({ addEventListener: () => {}, appendChild: () => {}, classList: { add: () => {} }, style: {} })
        };
        const window = { addEventListener: () => {} };
        """
        # Registrar estado de archivos antes de la prueba para verificar ausencia de archivos nuevos
        files_before = set(os.listdir('.')) | set(os.listdir('scripts'))

        node_res = subprocess.run(
            ["node", "--check", "-"],
            input=mock_header + js_code,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        files_after = set(os.listdir('.')) | set(os.listdir('scripts'))
        no_new_files = (files_before == files_after)

        check("13. Sintaxis JavaScript válida sin archivos temporales (Node stdin)",
              (node_res.returncode == 0 and no_new_files),
              "node --check - retorna 0 vía stdin sin crear archivos en repo",
              f"Código: {node_res.returncode}, Error: {node_res.stderr.strip() or 'Sin errores'}, Archivos nuevos: {list(files_after - files_before)}")
    else:
        check("13. Sintaxis JavaScript válida", False, "Bloque <script> encontrado", "No encontrado")

    # 14. Ausencia de referencias a catastro municipal
    has_catastro = "catastro vial" in html_code.lower() or "catastro municipal" in html_code.lower()
    check("14. Ausencia de afirmaciones de catastro vial municipal", not has_catastro, "Sin referencias falsas a catastro", f"Presente: {has_catastro}")

    # 15. Comprobación de documentos entregables obligatorios
    docs_to_check = [
        "src/index.html",
        "data/unidades_educativas_yapacani.geojson",
        "data/FICHA_TECNICA_DATOS.md",
        "docs/Informe_Academico_SIG_Yapacani.docx",
        "docs/Informe_Academico_SIG_Yapacani.pdf",
        "docs/GUION_DEFENSA_ORAL.md",
        "docs/INVESTIGACION_Y_SELECCION_TEMATICA.md",
        "README.md",
        "ESTADO_PROYECTO.md",
        "legacy/establecimientos_salud.geojson",
        "legacy/GUION_DEFENSA_SALUD_LEGACY.md",
        "legacy/README.md"
    ]
    all_docs_exist = all(os.path.exists(d) for d in docs_to_check)
    missing = [d for d in docs_to_check if not os.path.exists(d)]
    check("15. Integridad de documentos y rutas del proyecto",
          all_docs_exist,
          "Todos los 12 documentos existen",
          f"Faltantes: {missing if missing else 'Ninguno'}")

    # 16. Verificación de archivos legacy no referenciados activamente en index.html
    has_salud_in_html = "establecimientos_salud" in html_code
    check("16. Aplicación no carga datos de salud descartados", not has_salud_in_html, "Sin referencias a establecimientos_salud", f"Presente: {has_salud_in_html}")

    # 17. Verificación de consistencia del centroide en README, GUION, DOCX, PDF
    with open("README.md", "r", encoding="utf-8") as f:
        readme_text = f.read()
    with open("docs/GUION_DEFENSA_ORAL.md", "r", encoding="utf-8") as f:
        guion_text = f.read()
    with open("data/FICHA_TECNICA_DATOS.md", "r", encoding="utf-8") as f:
        ficha_text = f.read()

    centroid_str = "-17.4059882"
    c_readme = centroid_str in readme_text
    c_guion = centroid_str in guion_text
    c_ficha = centroid_str in ficha_text
    check("17. Consistencia del centroide en toda la documentación (-17.4059882)",
          (c_readme and c_guion and c_ficha),
          "Presente en README, GUION y FICHA TÉCNICA",
          f"README: {c_readme}, GUION: {c_guion}, FICHA: {c_ficha}")

    # 18. Verificación de la observación de 67.1 m vs 85 m
    has_85m = "85 metros" in html_code or "85 metros" in readme_text or "85 metros" in guion_text or "85 metros" in ficha_text
    check("18. Corrección de la distancia EDU-001 a EDU-003 (67,1 m vs 85 m)",
          not has_85m,
          "Cifra de 85 m completamente erradicada",
          f"Aparición de 85 metros: {has_85m}")

    # 19. [CORRECCIÓN D-01] Ausencia de expresiones geodésicas confusas
    with open("ESTADO_PROYECTO.md", "r", encoding="utf-8") as f:
        estado_text = f.read()

    err_terms = ["ortodrómica euclidiana", "euclidiana sobre el elipsoide", "directamente sobre el elipsoide"]
    found_err_terms = []
    for t in err_terms:
        if t in readme_text.lower() or t in guion_text.lower() or t in estado_text.lower() or t in html_code.lower():
            found_err_terms.append(t)
    check("19. [D-01] Ausencia de terminología que confunda cálculo esférico con elipsoidal",
          len(found_err_terms) == 0,
          "0 expresiones incorrectas detectadas",
          f"Detectadas: {found_err_terms if found_err_terms else 'Ninguna'}")

    # 20. [CORRECCIÓN D-02] Sustitución de 'Catálogo Oficial' por 'Dataset Académico de Trabajo'
    has_cat_oficial_readme = "catálogo oficial" in readme_text.lower() or "catálogo de entidades geográficas" in readme_text.lower()
    has_dataset_academico = "dataset académico de trabajo" in readme_text.lower() and "dataset académico de trabajo" in html_code.lower()
    check("20. [D-02] Sustitución de denominación oficial por 'Dataset Académico de Trabajo'",
          (not has_cat_oficial_readme and has_dataset_academico),
          "Denominación 'Dataset Académico de Trabajo' en README y src/index.html",
          f"Catálogo Oficial en README: {has_cat_oficial_readme}, Dataset Académico presente: {has_dataset_academico}")

    total_pass = sum(1 for r in results if r["status"] == "PASS")
    total_fail = sum(1 for r in results if r["status"] == "FAIL")
    print(f"\n==========================================")
    print(f"RESUMEN DE PRUEBAS: {total_pass} PASS | {total_fail} FAIL")
    print(f"==========================================")

if __name__ == "__main__":
    run_tests()
