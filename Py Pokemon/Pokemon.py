import requests

BASE_URL = "https://pokeapi.co/api/v2/pokemon"


def obtener_pokemon(nombre):
    nombre = nombre.strip().lower().replace(" ", "-")
    if not nombre:
        print("Debes ingresar un nombre o número.")
        return None

    try:
        response = requests.get(f"{BASE_URL}/{nombre}", timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
        return None

    if response.status_code == 200:
        return response.json()
    elif response.status_code == 404:
        print(f"Pokémon '{nombre}' no encontrado.")
    else:
        print(f"Error inesperado: {response.status_code}")
    return None


def mostrar_movimientos(datos):
    movimientos = sorted(m["move"]["name"] for m in datos["moves"])
    print(f"\nMovimientos de {datos['name'].capitalize()} ({len(movimientos)}):")
    for m in movimientos:
        print(f"- {m}")


def mostrar_stats(datos):
    print(f"\nStats de {datos['name'].capitalize()}:")
    for s in datos["stats"]:
        print(f"- {s['stat']['name']}: {s['base_stat']}")


def mostrar_info(datos):
    tipos = [t["type"]["name"] for t in datos["types"]]
    habilidades = [a["ability"]["name"] for a in datos["abilities"]]
    print(f"\n{datos['name'].capitalize()} (#{datos['id']})")
    print(f"Tipos: {', '.join(tipos)}")
    print(f"Habilidades: {', '.join(habilidades)}")
    print(f"Altura: {datos['height'] / 10} m")
    print(f"Peso: {datos['weight'] / 10} kg")
    print(f"Sprite: {datos['sprites']['front_default']}")


def main():
    while True:
        print("\n1) Info general  2) Stats  3) Movimientos  4) Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "4":
            print("¡Hasta luego!")
            break
        if opcion not in {"1", "2", "3"}:
            print("Opción inválida.")
            continue

        datos = obtener_pokemon(input("Pokémon (nombre o número): "))
        if datos is None:
            continue

        if opcion == "1":
            mostrar_info(datos)
        elif opcion == "2":
            mostrar_stats(datos)
        else:
            mostrar_movimientos(datos)


if __name__ == "__main__":
    main()