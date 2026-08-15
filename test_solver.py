import json

from core.solver import solve


# Carrega o banco de Pokémon
with open(
    "database/pokemon.json",
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


# Cria uma forma rápida de encontrar
# Pokémon pelo nome
pokemon_by_name = {
    pokemon["name"]: pokemon
    for pokemon in pokemon_list
}


# Pokémon do desafio de hoje
pokemon_names = [
    "murkrow",
    "slowbro",
    "ambipom",
    "chikorita",
    "horsea",
    "palpitoad"
]


# Busca os dados completos dos Pokémon
pokemon_challenge = [
    pokemon_by_name[name]
    for name in pokemon_names
]


# Regras na ordem em que aparecem
# nas ligações do desafio
rules = [
    "NEWER_GENERATION",
    "SUPER_EFFECTIVE",
    "SAME_STAGE",
    "SUPER_EFFECTIVE",
    "SHARES_TYPE"
]


# Executa o solver
solutions = solve(
    pokemon_challenge,
    rules
)


print("=" * 50)
print("RESULTADO")
print("=" * 50)

print()

print(
    f"Soluções encontradas: "
    f"{len(solutions)}"
)

print()


# Mostra todas as soluções encontradas
for index, solution in enumerate(
    solutions,
    start=1
):

    print(
        f"Solução {index}:"
    )

    print(
        " → ".join(
            pokemon["name"]
            for pokemon in solution
        )
    )

    print()