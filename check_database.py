import json


# ============================================================
# CARREGAR BANCO
# ============================================================

with open(
    "database/pokemon.json",
    "r",
    encoding="utf-8"
) as file:

    pokemon_list = json.load(file)


# ============================================================
# CAMPOS OBRIGATÓRIOS
# ============================================================

required_fields = [
    "id",
    "name",
    "types",
    "generation",
    "stage",
    "color"
]


# ============================================================
# ESTATÍSTICAS
# ============================================================

errors = []

missing_fields = {}

empty_types = []

invalid_types = []

missing_generation = []

missing_stage = []

missing_color = []


valid_types = {
    "normal",
    "fire",
    "water",
    "electric",
    "grass",
    "ice",
    "fighting",
    "poison",
    "ground",
    "flying",
    "psychic",
    "bug",
    "rock",
    "ghost",
    "dragon",
    "dark",
    "steel",
    "fairy"
}


# ============================================================
# VERIFICAR CADA POKÉMON
# ============================================================

for pokemon in pokemon_list:

    name = pokemon.get(
        "name",
        "DESCONHECIDO"
    )

    # --------------------------------------------------------
    # CAMPOS AUSENTES
    # --------------------------------------------------------

    missing = [

        field

        for field in required_fields

        if field not in pokemon

    ]

    if missing:

        missing_fields[name] = missing

    # --------------------------------------------------------
    # TIPOS
    # --------------------------------------------------------

    types = pokemon.get(
        "types"
    )

    if not isinstance(
        types,
        list
    ) or len(types) == 0:

        empty_types.append(
            name
        )

    else:

        for pokemon_type in types:

            if pokemon_type not in valid_types:

                invalid_types.append(
                    f"{name}: {pokemon_type}"
                )

    # --------------------------------------------------------
    # GERAÇÃO
    # --------------------------------------------------------

    generation = pokemon.get(
        "generation"
    )

    if not isinstance(
        generation,
        int
    ):

        missing_generation.append(
            name
        )

    # --------------------------------------------------------
    # ESTÁGIO
    # --------------------------------------------------------

    stage = pokemon.get(
        "stage"
    )

    if not isinstance(
        stage,
        int
    ):

        missing_stage.append(
            name
        )

    # --------------------------------------------------------
    # COR
    # --------------------------------------------------------

    color = pokemon.get(
        "color"
    )

    if not color:

        missing_color.append(
            name
        )


# ============================================================
# RESULTADO
# ============================================================

print("=" * 60)

print(
    "VERIFICAÇÃO DO BANCO DE DADOS"
)

print("=" * 60)

print()

print(
    f"Total de Pokémon: {len(pokemon_list)}"
)

print()


# ============================================================
# CAMPOS
# ============================================================

print(
    "CAMPOS AUSENTES:"
)

if missing_fields:

    for name, fields in missing_fields.items():

        print(
            f"  {name}: {fields}"
        )

else:

    print(
        "  ✓ Nenhum"
    )

print()


# ============================================================
# TIPOS
# ============================================================

print(
    "TIPOS:"
)

if empty_types:

    print(
        f"  ✗ Pokémon sem tipo: "
        f"{len(empty_types)}"
    )

else:

    print(
        "  ✓ Todos possuem tipo"
    )


if invalid_types:

    print(
        "  ✗ Tipos inválidos:"
    )

    for item in invalid_types:

        print(
            f"    {item}"
        )

else:

    print(
        "  ✓ Todos os tipos são válidos"
    )

print()


# ============================================================
# GERAÇÃO
# ============================================================

print(
    "GERAÇÃO:"
)

if missing_generation:

    print(
        f"  ✗ Problemas: "
        f"{len(missing_generation)}"
    )

else:

    print(
        "  ✓ Todos possuem geração"
    )

print()


# ============================================================
# ESTÁGIO
# ============================================================

print(
    "ESTÁGIO EVOLUTIVO:"
)

if missing_stage:

    print(
        f"  ✗ Problemas: "
        f"{len(missing_stage)}"
    )

else:

    print(
        "  ✓ Todos possuem estágio"
    )

print()


# ============================================================
# COR
# ============================================================

print(
    "COR:"
)

if missing_color:

    print(
        f"  ✗ Pokémon sem cor: "
        f"{len(missing_color)}"
    )

else:

    print(
        "  ✓ Todos possuem cor"
    )

print()


# ============================================================
# EXEMPLOS
# ============================================================

print("=" * 60)

print(
    "EXEMPLOS DO BANCO"
)

print("=" * 60)

print()


examples = [

    "venusaur",
    "milotic",
    "chandelure",
    "electrode",
    "jynx"

]


for name in examples:

    pokemon = next(

        (
            p

            for p in pokemon_list

            if p["name"] == name

        ),

        None

    )

    if pokemon:

        print(
            f"Nome: {pokemon['name']}"
        )

        print(
            f"Número: {pokemon['id']}"
        )

        print(
            f"Tipos: {pokemon['types']}"
        )

        print(
            f"Geração: {pokemon['generation']}"
        )

        print(
            f"Estágio: {pokemon['stage']}"
        )

        print(
            f"Cor: {pokemon['color']}"
        )

        print(
            "-" * 40
        )


# ============================================================
# RESULTADO FINAL
# ============================================================

has_errors = (

    missing_fields
    or empty_types
    or invalid_types
    or missing_generation
    or missing_stage
    or missing_color

)


print()

print("=" * 60)

if has_errors:

    print(
        "⚠️ FORAM ENCONTRADOS PROBLEMAS."
    )

    print(
        "Precisamos corrigir o banco antes "
        "de continuar."
    )

else:

    print(
        "✅ BANCO DE DADOS VALIDADO!"
    )

    print(
        "Todos os 1025 Pokémon possuem "
        "as informações necessárias."
    )

print("=" * 60)