import json
import math

with open('data/unidades_educativas_yapacani.geojson', 'r', encoding='utf-8') as f:
    data = json.load(f)

features = data['features']

def haversine(coord1, coord2):
    lon1, lat1 = coord1
    lon2, lat2 = coord2
    R = 6371008.8  # Earth radius WGS84
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

print("=== COORDENADAS Y CENTROIDE ===")
lats = [f['geometry']['coordinates'][1] for f in features]
lons = [f['geometry']['coordinates'][0] for f in features]
c_lat = sum(lats) / len(lats)
c_lon = sum(lons) / len(lons)
print(f"Centroide Medio Exacto: Lat {c_lat:.7f}, Lon {c_lon:.7f}")
print(f"BBOX: [{min(lons):.7f}, {min(lats):.7f}, {max(lons):.7f}, {max(lats):.7f}]")

print("\n=== DISTANCIAS EN LÍNEA RECTA DESDE EDU-001 (U.E. Martín Cárdenas) ===")
p0 = features[0]['geometry']['coordinates']
for f in features:
    if f['id'] == 'EDU-001':
        continue
    p = f['geometry']['coordinates']
    d = haversine(p0, p)
    print(f"EDU-001 a {f['id']} ({f['properties']['nombre']}): {d:.1f} m")

print("\n=== DISTANCIAS ENTRE PARES CRÍTICOS ===")
# EDU-001 to EDU-003
p1 = features[0]['geometry']['coordinates']
p3 = features[2]['geometry']['coordinates']
print(f"EDU-001 a EDU-003: {haversine(p1, p3):.2f} m")

# EDU-004 (César Banzer) to EDU-002 (Simón Bolívar I)
p4 = features[3]['geometry']['coordinates']
p2 = features[1]['geometry']['coordinates']
print(f"EDU-004 a EDU-002 (Eje Norte-Sur Extremo): {haversine(p4, p2):.2f} m")
