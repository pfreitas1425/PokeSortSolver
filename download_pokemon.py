import json
import requests
from pathlib import Path


# Pasta onde o banco de dados será salvo
DATABASE_FOLDER = Path("database")

# Arquivo final
DATABASE_FILE = DATABASE_FOLDER / "pokemon.json"


def get_pokemon_data(pokemon_id):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    return data


def main():

    print("Iniciando download dos Pokémon...")
    print()

    DATABASE_FOLDER.mkdir(exist_ok=True)

    pokemon_list = []

    # Vamos começar com os 1025 Pokémon oficiais atuais
    for pokemon_id in range(1, 1026):

        print(f"Baixando Pokémon {pokemon_id}/1025...", end="\r")

        data = get_pokemon_data(pokemon_id)

        if data is None:
            continue

        pokemon = {
            "id": data["id"],
            "name": data["name"],
            "types": [
                type_data["type"]["name"]
                for type_data in data["types"]
            ],
            "generation": None,
            "stage": None
        }

        pokemon_list.append(pokemon)

    print()
    print()
    print(f"{len(pokemon_list)} Pokémon baixados.")

    with open(
        DATABASE_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            pokemon_list,
            file,
            ensure_ascii=False,
            indent=4
        )

    print()
    print("Banco de dados criado com sucesso!")
    print()
    print(f"Arquivo: {DATABASE_FILE}")


if __name__ == "__main__":
    main()