import json
import os
import subprocess
import re
import tempfile

def verify_all(save_report=False, report_path=None):
    report = {
        "technical_tests": {},
        "markers_test": {},
        "selection_edu001": {},
        "inverse_selection": {},
        "regression_entities": {},
        "filters_test": {},
        "tabs_test": {}
    }

    # 1. PRUEBA TÉCNICA 1: Node syntax check
    with open("src/index.html", "r", encoding="utf-8") as f:
        html_code = f.read()

    js_match = re.search(r"<script>([\s\S]*?)</script>", html_code)
    if js_match:
        js_code = js_match.group(1)
        mock = """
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
        res_node = subprocess.run(["node", "--check", "-"], input=mock + js_code, capture_output=True, text=True, encoding="utf-8")
        report["technical_tests"]["node_check"] = "PASS" if res_node.returncode == 0 else f"FAIL ({res_node.stderr})"
    else:
        report["technical_tests"]["node_check"] = "FAIL (No script block)"

    # 2. PRUEBA TÉCNICA 2: python scripts/test_validation.py
    res_val = subprocess.run(["python", "scripts/test_validation.py"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    report["technical_tests"]["validation_suite"] = "PASS (20/20)" if res_val.stdout and "20 PASS | 0 FAIL" in res_val.stdout else "FAIL"

    # 3. PRUEBA TÉCNICA 3: GeoJSON no modificado
    res_git = subprocess.run(["git", "status"], capture_output=True, text=True) # Repo no git, verificar archivo directamente
    with open("data/unidades_educativas_yapacani.geojson", "r", encoding="utf-8") as f:
        gj = json.load(f)
    report["technical_tests"]["geojson_untouched"] = "PASS" if len(gj["features"]) == 8 and gj["features"][0]["properties"]["id"] == "EDU-001" else "FAIL"

    # 4. PRUEBA DE EJECUCIÓN COMPLETA EN RUNTIME CON NAVEGADOR
    EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    
    # Inyectamos suite de aserciones en un archivo temporal de test
    test_suite_js = """
    <script>
      window.addEventListener('load', () => {
        setTimeout(() => {
          const res = {
            total_markers: 0,
            markers_per_layer: {},
            coords_match: true,
            edu001_card_click: false,
            edu001_popup_text: '',
            edu001_inspector_title: '',
            edu001_inspector_id: '',
            edu001_inspector_street: '',
            edu001_inspector_type: '',
            edu001_card_selected: false,
            edu001_marker_click: false,
            edu002_fiscal_ok: false,
            edu005_convenio_ok: false,
            edu006_privado_ok: false,
            edu008_fiscal_ok: false,
            filter_fiscal_count: 0,
            filter_convenio_count: 0,
            filter_privado_count: 0,
            filter_all_count: 0,
            tab_navigation_ok: false
          };

          // A. Marcadores y capas
          const feats = SCHOOLS_GEOJSON.features;
          res.total_markers = feats.filter(f => !!f._marker).length;

          let fCount = 0, cCount = 0, pCount = 0;
          feats.forEach(f => {
            const t = getEntityAdminType(f.properties);
            if (t === 'fiscal') fCount++;
            if (t === 'convenio') cCount++;
            if (t === 'privado') pCount++;
            const ll = f._marker.getLatLng();
            if (Math.abs(ll.lat - f.properties.latitud) > 1e-4 || Math.abs(ll.lng - f.properties.longitud) > 1e-4) {
              res.coords_match = false;
            }
          });
          res.markers_per_layer = { fiscal: fCount, convenio: cCount, privado: pCount };

          // B. Caso Principal: Tarjeta EDU-001
          const card001 = document.getElementById('item-EDU-001');
          if (card001) {
            card001.click();
            res.edu001_card_click = (selectedEntityId === 'EDU-001');
            res.edu001_card_selected = card001.classList.contains('selected');
            const m001 = feats[0]._marker;
            if (m001 && m001.getPopup()) {
              res.edu001_popup_text = m001.getPopup().getContent();
            }
            const insp = document.getElementById('inspector-content');
            if (insp) {
              const h4 = insp.querySelector('h4');
              res.edu001_inspector_title = h4 ? h4.textContent : '';
              const idVal = insp.querySelector('.value-attr');
              res.edu001_inspector_id = idVal ? idVal.textContent : '';
              const tags = insp.querySelectorAll('.entity-item-tag');
              res.edu001_inspector_type = tags.length ? tags[0].textContent : '';
            }
          }

          // C. Prueba Inversa: Clic en marcador EDU-001
          if (feats[0]._marker) {
            feats[0]._marker.fire('click');
            res.edu001_marker_click = (selectedEntityId === 'EDU-001');
          }

          // D. Regresión entidades
          selectEntity('EDU-002', true);
          res.edu002_fiscal_ok = (selectedEntityId === 'EDU-002' && getEntityAdminType(feats[1].properties) === 'fiscal');

          selectEntity('EDU-005', true);
          res.edu005_convenio_ok = (selectedEntityId === 'EDU-005' && getEntityAdminType(feats[4].properties) === 'convenio');

          selectEntity('EDU-006', true);
          res.edu006_privado_ok = (selectedEntityId === 'EDU-006' && getEntityAdminType(feats[5].properties) === 'privado');

          selectEntity('EDU-008', true);
          res.edu008_fiscal_ok = (selectedEntityId === 'EDU-008' && getEntityAdminType(feats[7].properties) === 'fiscal');

          // Volver a EDU-001
          selectEntity('EDU-001', true);

          // E. Filtros
          const btnF = document.querySelector('button[data-filter="fiscal"]');
          applyTypeFilter('fiscal', btnF);
          res.filter_fiscal_count = document.querySelectorAll('.entity-item').length;

          const btnC = document.querySelector('button[data-filter="convenio"]');
          applyTypeFilter('convenio', btnC);
          res.filter_convenio_count = document.querySelectorAll('.entity-item').length;

          const btnP = document.querySelector('button[data-filter="privado"]');
          applyTypeFilter('privado', btnP);
          res.filter_privado_count = document.querySelectorAll('.entity-item').length;

          const btnAll = document.querySelector('button[data-filter="all"]');
          applyTypeFilter('all', btnAll);
          res.filter_all_count = document.querySelectorAll('.entity-item').length;

          // F. Pestañas
          switchRightTab('tab-analysis');
          const aActive = document.getElementById('tab-analysis').classList.contains('active');
          switchRightTab('tab-table');
          const tActive = document.getElementById('tab-table').classList.contains('active');
          switchRightTab('tab-inspector');
          const iActive = document.getElementById('tab-inspector').classList.contains('active');
          res.tab_navigation_ok = (aActive && tActive && iActive);

          console.log('BROWSER_VERIFY_JSON_START' + JSON.stringify(res) + 'BROWSER_VERIFY_JSON_END');
        }, 1200);
      });
    </script>
    </body>
    """

    test_page = html_code.replace("</body>", test_suite_js, 1)
    test_page_path = os.path.abspath("scripts/test_runtime_verify.html")
    try:
        with open(test_page_path, "w", encoding="utf-8") as f:
            f.write(test_page)

        with tempfile.TemporaryDirectory(prefix="edge_verify_r4_") as user_data_dir:
            cmd = [
                EDGE_PATH,
                "--headless=new",
                "--window-size=1920,1080",
                f"--user-data-dir={user_data_dir}",
                "--enable-logging=stderr",
                "--v=1",
                "--virtual-time-budget=5000",
                "file:///" + test_page_path.replace("\\", "/")
            ]
            res_edge = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
            out = res_edge.stdout + res_edge.stderr

            if "BROWSER_VERIFY_JSON_START" in out:
                b_json = out.split("BROWSER_VERIFY_JSON_START")[1].split("BROWSER_VERIFY_JSON_END")[0]
                data = json.loads(b_json)
                if save_report:
                    target_file = report_path or "docs/evidence_selection_r4/full_verification_report.json"
                    os.makedirs(os.path.dirname(os.path.abspath(target_file)), exist_ok=True)
                    with open(target_file, "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=2, ensure_ascii=False)
                    print(f"RESULTADOS COMPLETOS EN MOTOR EDGE GUARDADOS EN {target_file}")
                else:
                    print("RESULTADOS COMPLETOS EN MOTOR EDGE VERIFICADOS EN MEMORIA (sin persistir en repo)")
                print("Resumen:")
                print("  - Total marcadores:", data.get("total_markers"))
                print("  - Capas:", data.get("markers_per_layer"))
                print("  - Coordenadas coinciden:", data.get("coords_match"))
                print("  - Clic en tarjeta EDU-001:", data.get("edu001_card_click"))
                print("  - Clic en marcador EDU-001:", data.get("edu001_marker_click"))
                print("  - Tarjeta resaltada:", data.get("edu001_card_selected"))
                print("  - Regresion (EDU-002, EDU-005, EDU-006, EDU-008):", data.get("edu002_fiscal_ok") and data.get("edu005_convenio_ok") and data.get("edu006_privado_ok") and data.get("edu008_fiscal_ok"))
                print("  - Filtros (5 fiscal, 2 convenio, 1 privado, 8 all):", (data.get("filter_fiscal_count") == 5 and data.get("filter_convenio_count") == 2 and data.get("filter_privado_count") == 1 and data.get("filter_all_count") == 8))
                print("  - Navegacion de pestanas:", data.get("tab_navigation_ok"))
            else:
                print("No se encontró salida JSON:")
                for l in out.splitlines():
                    if "CONSOLE" in l or "Error" in l:
                        print(l)
    finally:
        # Limpiar archivo temporal de test para no dejar archivos residuales
        if os.path.exists(test_page_path):
            os.remove(test_page_path)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Verificación integral de interactividad y selección R4")
    parser.add_argument("--save-report", action="store_true", help="Guardar informe de verificación JSON en disco")
    parser.add_argument("--report-path", type=str, default=None, help="Ruta de destino para el informe JSON (opcional)")
    args = parser.parse_args()
    verify_all(save_report=args.save_report, report_path=args.report_path)
