import json

from core.rules import (
    is_more_evolved,
    is_newer_generation,
    is_same_stage,
    shares_type,
    is_super_effective
)


# Carrega o banco
with open(
    "database/pokemon.json",
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


# Cria um dicionário para encontrar
# Pokémon pelo nome rapidamente.
pokemon_by_name = {
    pokemon["name"]: pokemon
    for pokemon in pokemon_list
}


# Pega alguns Pokémon para testar
venusaur = pokemon_by_name["venusaur"]
bulbasaur = pokemon_by_name["bulbasaur"]

fire_pokemon = pokemon_by_name["torchic"]
grass_pokemon = pokemon_by_name["bulbasaur"]

water_pokemon = pokemon_by_name["seismitoad"]

sceptile = pokemon_by_name["sceptile"]
meganium = pokemon_by_name["meganium"]


print("=" * 50)
print("TESTE 1 - EVOLUÇÃO")
print("=" * 50)

print(
    "Venusaur > Bulbasaur:",
    is_more_evolved(
        venusaur,
        bulbasaur
    )
)


print()
print("=" * 50)
print("TESTE 2 - GERAÇÃO")
print("=" * 50)

print(
    "Sceptile > Meganium:",
    is_newer_generation(
        sceptile,
        meganium
    )
)


print()
print("=" * 50)
print("TESTE 3 - TIPO COMPARTILHADO")
print("=" * 50)

print(
    "Sceptile e Meganium compartilham tipo:",
    shares_type(
        sceptile,
        meganium
    )
)


print()
print("=" * 50)
print("TESTE 4 - SUPER EFETIVO")
print("=" * 50)

print(
    "Torchic > Bulbasaur:",
    is_super_effective(
        fire_pokemon,
        grass_pokemon
    )
)


print()
print("=" * 50)
print("TESTE 5 - NÃO SUPER EFETIVO")
print("=" * 50)

print(
    "Torchic > Seismitoad:",
    is_super_effective(
        fire_pokemon,
        water_pokemon
    )
)
print()
print("=" * 50)
print("TESTE 6 - MESMO ESTÁGIO")
print("=" * 50)

print(
    "Sceptile e Venusaur estão no mesmo estágio:",
    is_same_stage(
        sceptile,
        venusaur
    )
)