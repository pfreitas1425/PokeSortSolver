import json


# ============================================================
# CARREGAR BANCO
# ============================================================

with open(

    "database/pokemon.json",

    "r",

    encoding="utf-8"

) as file:

    pokemon_list = json.load(
        file
    )


# ============================================================
# POKÉMON PARA TESTAR
# ============================================================

pokemon_names = [

    "venusaur",

    "nidoqueen",

    "meganium",

    "charizard",

    "pikachu",

    "gengar"

]


# ============================================================
# PROCURAR E MOSTRAR
# ============================================================

for name in pokemon_names:

    pokemon_found = None


    for pokemon in pokemon_list:

        if pokemon["name"] == name:

            pokemon_found = pokemon

            break


    if pokemon_found:

        print(
            "========================================"
        )

        print(

            f"Nome: "
            f"{pokemon_found['name']}"

        )

        print(

            f"Cor: "
            f"{pokemon_found.get('color')}"

        )

        print(
            "========================================"
        )


print()

print(

    "Total de Pokémon no banco:",

    len(pokemon_list)

)