# Lista de equipos
equipos = {
    "Brasil": {"puntos": 0, "gf": 0, "gc": 0},
    "Argentina": {"puntos": 0, "gf": 0, "gc": 0},
    "Francia": {"puntos": 0, "gf": 0, "gc": 0},
    "España": {"puntos": 0, "gf": 0, "gc": 0}
}

def pedir_goles(mensaje):
    while True:
        valor = input(mensaje)
        if valor.isdigit():
            return int(valor)
        else:
            print("Error: debes escribir un número de goles.")

cantidad = int(input("¿Cuántos partidos desea registrar?: "))

for i in range(cantidad):
    print(f"\nPartido {i+1}")

    equipo1 = input("Equipo 1: ")
    goles1 = pedir_goles("Goles de Equipo 1: ")

    equipo2 = input("Equipo 2: ")
    goles2 = pedir_goles("Goles de Equipo 2: ")

    # Actualizar estadísticas
    equipos[equipo1]["gf"] += goles1
    equipos[equipo1]["gc"] += goles2

    equipos[equipo2]["gf"] += goles2
    equipos[equipo2]["gc"] += goles1

    # Puntos
    if goles1 > goles2:
        equipos[equipo1]["puntos"] += 3
    elif goles2 > goles1:
        equipos[equipo2]["puntos"] += 3
    else:
        equipos[equipo1]["puntos"] += 1
        equipos[equipo2]["puntos"] += 1

# Tabla de posiciones
print("\nTABLA DE POSICIONES")
print("-" * 40)

tabla = sorted(
    equipos.items(),
    key=lambda x: (x[1]["puntos"], x[1]["gf"] - x[1]["gc"]),
    reverse=True
)

for posicion, (equipo, datos) in enumerate(tabla, start=1):
    dg = datos["gf"] - datos["gc"]
    print(f"{posicion}. {equipo} | Pts: {datos['puntos']} | GF: {datos['gf']} | GC: {datos['gc']} | DG: {dg}")