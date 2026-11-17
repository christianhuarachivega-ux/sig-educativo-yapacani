import json
import math
import os
import subprocess
import re

print("=== CHECK 1 & 2: BÚSQUEDA DE TÉRMINOS INCORRECTOS ===")
active_files = [
    'README.md',
    'ESTADO_PROYECTO.md',
    'src/index.html',
    'data/FICHA_TECNICA_DATOS.md',
    'data/unidades_educativas_yapacani.geojson',
    'docs/GUION_DEFENSA_ORAL.md',
    'docs/INVESTIGACION_Y_SELECCION_TEMATICA.md'
]

banned_patterns = [
    r'ortodr[oó]mica euclidiana',
    r'euclidiana sobre el elipsoide',
    r'directamente sobre el elipsoide',
    r'CAT[AÁ]LOGO OFICIAL',
    r'Cat[aá]logo [Oo]ficial',
    r'dataset oficial',
    r'DATASET OFICIAL'
]

found_banned = []
for f in active_files:
    with open(f, 'r', encoding='utf-8') as fh:
        content = fh.read()
    for bp in banned_patterns:
        m = re.findall(bp, content, re.IGNORECASE)
        if m:
            found_banned.append((f, bp, m))

print(f"Términos prohibidos encontrados: {len(found_banned)}")
if found_banned:
    for fb in found_banned:
        print(f"  En {fb[0]}: patrón '{fb[1]}' -> {fb[2]}")
else:
    print("  -> 0 términos incorrectos encontrados en archivos activos.")

print("\n=== CHECK 6 & 7: ESTADO DE LAS OCHO ENTIDADES Y COORDENADAS ===")
with open('data/unidades_educativas_yapacani.geojson', 'r', encoding='utf-8') as fh:
    gj = json.load(fh)

features = gj['features']
print(f"Total entidades: {len(features)}")
expected_coords = {
    "EDU-001": [-63.8845063, -17.4066276],
    "EDU-002": [-63.8820375, -17.4129310],
    "EDU-003": [-63.8843468, -17.4060437],
    "EDU-004": [-63.8813011, -17.3999602],
    "EDU-005": [-63.8864185, -17.4101666],
    "EDU-006": [-63.8856066, -17.4050986],
    "EDU-007": [-63.8813082, -17.4015653],
    "EDU-008": [-63.8763545, -17.4055125]
}

coords_ok = True
for f in features:
    fid = f['id']
    coords = f['geometry']['coordinates']
    exp = expected_coords[fid]
    matches = (abs(coords[0] - exp[0]) < 1e-7 and abs(coords[1] - exp[1]) < 1e-7)
    if not matches:
        coords_ok = False
        print(f"  ERROR {fid}: {coords} != {exp}")
    else:
        print(f"  {fid}: {f['properties']['nombre']} | Coords: {coords} [INALTERADO]")

print(f"Todas las coordenadas inalteradas: {coords_ok}")

print("\n=== CHECK 8: CENTROIDE Y BBOX ===")
lats = [f['geometry']['coordinates'][1] for f in features]
lons = [f['geometry']['coordinates'][0] for f in features]
c_lat = sum(lats) / len(lats)
c_lon = sum(lons) / len(lons)
print(f"Centroide exacto: Lat {c_lat:.7f}, Lon {c_lon:.7f}")
print(f"BBOX exacto: [{min(lons):.7f}, {min(lats):.7f}, {max(lons):.7f}, {max(lats):.7f}]")

print("\n=== CHECK 9: DISTANCIA EDU-001 A EDU-003 ===")
def haversine(c1, c2):
    R = 6371008.8
    phi1, phi2 = math.radians(c1[1]), math.radians(c2[1])
    dphi = math.radians(c2[1] - c1[1])
    dlam = math.radians(c2[0] - c1[0])
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlam/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

p1 = features[0]['geometry']['coordinates']
p3 = features[2]['geometry']['coordinates']
d = haversine(p1, p3)
print(f"Distancia EDU-001 a EDU-003: {d:.2f} m")

print("\n=== CHECK 10: ARCHIVOS DOCX Y PDF ===")
docx_path = 'docs/Informe_Academico_SIG_Yapacani.docx'
pdf_path = 'docs/Informe_Academico_SIG_Yapacani.pdf'
print(f"DOCX: {docx_path} ({os.path.getsize(docx_path)} bytes, mtime: {os.path.getmtime(docx_path)})")
print(f"PDF:  {pdf_path} ({os.path.getsize(pdf_path)} bytes, mtime: {os.path.getmtime(pdf_path)})")
