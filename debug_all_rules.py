import json
import itertools

from core.rules import check_rule


with open(
    "database/pokemon.json",
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


pokemon_by_name = {
    pokemon["name"]: pokemon
    for pokemon in pokemon_list
}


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


rules = [
    "MORE_EVOLVED",
    "SUPER_EFFECTIVE",
    "NEWER_GENERATION",
    "SHARES_TYPE",
    "SUPER_EFFECTIVE"
]


print("=" * 60)
print("PROCURANDO TODAS AS ORDENS POSSÍVEIS")
print("=" * 60)

solutions = []


for order in itertools.permutations(
    pokemon_challenge
):

    valid = True

    for i in range(5):

        if not check_rule(
            order[i],
            order[i + 1],
            rules[i]
        ):

            valid = False
            break

    if valid:

        solutions.append(order)


print()
print(
    f"Soluções encontradas: {len(solutions)}"
)

print()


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