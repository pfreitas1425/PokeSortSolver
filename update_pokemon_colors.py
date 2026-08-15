import json
import time
import requests


# ============================================================
# CONFIGURAÇÕES
# ============================================================

POKEMON_FILE = "database/pokemon.json"

BASE_URL = "https://pokeapi.co/api/v2/pokemon-species/"


# ============================================================
# CARREGAR BANCO
# ============================================================

with open(
    POKEMON_FILE,
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


print(
    "Iniciando atualização das cores..."
)

print(
    f"Total de Pokémon: {len(pokemon_list)}"
)


# ============================================================
# PROCESSAR POKÉMON
# ============================================================

for index, pokemon in enumerate(

    pokemon_list,

    start=1

):

    pokemon_id = pokemon["id"]

    pokemon_name = pokemon["name"]


    print(

        f"Processando "
        f"{index}/{len(pokemon_list)}: "
        f"{pokemon_name}"

    )


    try:

        # ----------------------------------------------------
        # CONSULTAR API
        # ----------------------------------------------------

        url = (

            f"{BASE_URL}"

            f"{pokemon_id}"

        )


        response = requests.get(

            url,

            timeout=30

        )


        response.raise_for_status()


        data = response.json()


        # ----------------------------------------------------
        # PEGAR A COR
        # ----------------------------------------------------

        color_data = data.get(

            "color"

        )


        if color_data:

            pokemon["color"] = (

                color_data["name"]

            )

        else:

            pokemon["color"] = None


    except Exception as error:

        print(

            f"Erro ao processar "
            f"{pokemon_name}: "
            f"{error}"

        )


        pokemon["color"] = None


    # Pequena pausa para evitar
    # sobrecarregar a API.
    time.sleep(
        0.05
    )


# ============================================================
# SALVAR BANCO ATUALIZADO
# ============================================================

with open(

    POKEMON_FILE,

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

print(
    "========================================"
)

print(
    "Banco de dados atualizado!"
)

print(
    "As cores foram adicionadas."
)

print(
    f"Arquivo: {POKEMON_FILE}"
)

print(
    "========================================"
)