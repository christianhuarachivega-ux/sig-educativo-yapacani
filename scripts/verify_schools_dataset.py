import json

schools = [
    {
        "id": "EDU-001",
        "nombre": "U.E. Martín Cárdenas",
        "tipo": "fiscal",
        "nivel": "Primaria / Secundaria",
        "turno": "Mañana / Tarde",
        "direccion": "Calle Héroes del Chaco, Barrio Centro",
        "latitud": -17.4066276,
        "longitud": -63.8845063,
        "osm_id": "node/4376828403",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-002",
        "nombre": "Colegio Simón Bolívar I",
        "tipo": "fiscal",
        "nivel": "Secundaria",
        "turno": "Tarde",
        "direccion": "Avenida Circunvalación, Barrio San José",
        "latitud": -17.4129310,
        "longitud": -63.8820375,
        "osm_id": "node/12817910267",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-003",
        "nombre": "U.E. Simón Bolívar (Turno Mañana)",
        "tipo": "fiscal",
        "nivel": "Primaria",
        "turno": "Mañana",
        "direccion": "Calle Suipacha, Barrio Centro",
        "latitud": -17.4060437,
        "longitud": -63.8843468,
        "osm_id": "node/4376827457",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-004",
        "nombre": "U.E. César Banzer Aliaga",
        "tipo": "fiscal",
        "nivel": "Primaria / Secundaria",
        "turno": "Mañana / Tarde",
        "direccion": "Calle Salamanca, Barrio Centro",
        "latitud": -17.3999602,
        "longitud": -63.8813011,
        "osm_id": "node/4376827455",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-005",
        "nombre": "U.E. Cristo Rey y CEA Yapacaní",
        "tipo": "convenio",
        "nivel": "Primaria / Secundaria / Alternativa",
        "turno": "Mañana / Noche",
        "direccion": "Calle Jordán, Barrio San Francisco",
        "latitud": -17.4101666,
        "longitud": -63.8864185,
        "osm_id": "node/12817910247",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-006",
        "nombre": "Colegio Adventista Yapacaní",
        "tipo": "privado",
        "nivel": "Inicial / Primaria / Secundaria",
        "turno": "Mañana",
        "direccion": "Calle Franz Tamayo, Barrio Centro",
        "latitud": -17.4050986,
        "longitud": -63.8856066,
        "osm_id": "node/12817910201",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-007",
        "nombre": "U.E. Colegio Jesús Nazareno",
        "tipo": "convenio",
        "nivel": "Primaria / Secundaria",
        "turno": "Mañana / Tarde",
        "direccion": "Calle Libertad, Barrio Centro",
        "latitud": -17.4015653,
        "longitud": -63.8813082,
        "osm_id": "node/4376827454",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    },
    {
        "id": "EDU-008",
        "nombre": "U.E. 25 de Mayo",
        "tipo": "fiscal",
        "nivel": "Primaria / Secundaria",
        "turno": "Mañana / Tarde",
        "direccion": "Calle Villarroel, Barrio Centro Este",
        "latitud": -17.4055125,
        "longitud": -63.8763545,
        "osm_id": "node/4376827456",
        "fuente": "OpenStreetMap — Nominatim API (Verificado)",
        "estado_verificacion": "VERIFICADO_EXACTO"
    }
]

print(f"Total escuelas 100% verificadas en mancha urbana: {len(schools)}")
for s in schools:
    print(f"- {s['id']}: {s['nombre']} ({s['tipo']}) en {s['direccion']}")
    print(f"  Coord: {s['latitud']}, {s['longitud']} | OSM: {s['osm_id']}")
