import json

from core.rules import check_rule


# Carrega o banco
with open(
    "database/pokemon.json",
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


# Cria dicionário para buscar Pokémon
pokemon_by_name = {
    pokemon["name"]: pokemon
    for pokemon in pokemon_list
}


# Pokémon do desafio
pokemon_names = [
    "seismitoad",
    "sigilyph",
    "gurdurr",
    "roserade",
    "torchic",
    "meganium"
]


pokemon_challenge = [
    pokemon_by_name[name]
    for name in pokemon_names
]


# Regras
rules = [
    "MORE_EVOLVED",
    "SUPER_EFFECTIVE",
    "NEWER_GENERATION",
    "SHARES_TYPE",
    "SUPER_EFFECTIVE"
]


print("=" * 60)
print("TESTE DE TODAS AS LIGAÇÕES")
print("=" * 60)


for i in range(5):

    pokemon_a = pokemon_challenge[i]

    pokemon_b = pokemon_challenge[i + 1]

    rule = rules[i]

    result = check_rule(
        pokemon_a,
        pokemon_b,
        rule
    )

    print()
    print(
        f"{i + 1}."
    )

    print(
        f"{pokemon_a['name']} "
        f"→ "
        f"{pokemon_b['name']}"
    )

    print(
        f"Tipos: "
        f"{pokemon_a['types']} "
        f"→ "
        f"{pokemon_b['types']}"
    )

    print(
        f"Regra: {rule}"
    )

    print(
        f"Resultado: {result}"
    )