import json
import requests
from pathlib import Path


DATABASE_FILE = Path("database/pokemon.json")


# Converte o nome da geração da PokéAPI
# para um número.
GENERATION_MAP = {
    "generation-i": 1,
    "generation-ii": 2,
    "generation-iii": 3,
    "generation-iv": 4,
    "generation-v": 5,
    "generation-vi": 6,
    "generation-vii": 7,
    "generation-viii": 8,
    "generation-ix": 9
}


def get_species_data(pokemon_id):
    """
    Busca os dados da espécie do Pokémon.
    """

    url = (
        f"https://pokeapi.co/api/v2/pokemon-species/"
        f"{pokemon_id}"
    )

    response = requests.get(url)

    if response.status_code != 200:
        return None

    return response.json()


def get_generation(species_data):
    """
    Descobre a geração em que o Pokémon foi introduzido.
    """

    generation_name = (
        species_data["generation"]["name"]
    )

    return GENERATION_MAP.get(
        generation_name
    )


def find_stage(chain, pokemon_name, stage=0):
    """
    Procura o Pokémon dentro da cadeia evolutiva
    e retorna seu estágio.

    Exemplo:

    Bulbasaur = 0
    Ivysaur   = 1
    Venusaur  = 2
    """

    current_name = (
        chain["species"]["name"]
    )

    if current_name == pokemon_name:
        return stage

    for evolution in chain["evolves_to"]:

        result = find_stage(
            evolution,
            pokemon_name,
            stage + 1
        )

        if result is not None:
            return result

    return None


def get_stage(species_data):
    """
    Descobre o estágio evolutivo do Pokémon.
    """

    evolution_chain_url = (
        species_data["evolution_chain"]["url"]
    )

    response = requests.get(
        evolution_chain_url
    )

    if response.status_code != 200:
        return None

    evolution_data = response.json()

    pokemon_name = species_data["name"]

    return find_stage(
        evolution_data["chain"],
        pokemon_name
    )


def main():

    print(
        "Abrindo banco de dados..."
    )

    with open(
        DATABASE_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        pokemon_list = json.load(file)

    print(
        f"{len(pokemon_list)} Pokémon encontrados."
    )

    print()
    print(
        "Atualizando geração e estágio evolutivo..."
    )
    print()

    # Guarda os dados das cadeias evolutivas
    # para evitar baixar a mesma cadeia várias vezes.
    evolution_cache = {}

    for index, pokemon in enumerate(
        pokemon_list,
        start=1
    ):

        print(
            f"Processando "
            f"{index}/{len(pokemon_list)}: "
            f"{pokemon['name']}",
            end="\r"
        )

        pokemon_id = pokemon["id"]

        species_data = get_species_data(
            pokemon_id
        )

        if species_data is None:
            continue

        # Geração
        pokemon["generation"] = (
            get_generation(
                species_data
            )
        )

        # URL da cadeia evolutiva
        evolution_chain_url = (
            species_data[
                "evolution_chain"
            ]["url"]
        )

        # Se ainda não temos essa cadeia no cache,
        # vamos baixá-la.
        if (
            evolution_chain_url
            not in evolution_cache
        ):

            response = requests.get(
                evolution_chain_url
            )

            if response.status_code == 200:

                evolution_cache[
                    evolution_chain_url
                ] = response.json()

            else:

                evolution_cache[
                    evolution_chain_url
                ] = None

        evolution_data = (
            evolution_cache[
                evolution_chain_url
            ]
        )

        if evolution_data is not None:

            pokemon["stage"] = find_stage(
                evolution_data["chain"],
                species_data["name"]
            )

    print()
    print()

    # Salva os dados atualizados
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

    print(
        "Banco de dados atualizado com sucesso!"
    )

    print()
    print(
        "Geração e estágio evolutivo "
        "foram adicionados."
    )


if __name__ == "__main__":
    main()