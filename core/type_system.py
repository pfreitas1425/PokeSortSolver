# ============================================================
# SISTEMA DE TIPOS DOS POKÉMON
# ============================================================


def get_primary_type(pokemon):
    """
    Retorna o tipo principal do Pokémon.

    O primeiro tipo armazenado no banco é sempre
    considerado o tipo principal.
    """

    types = pokemon.get(
        "types",
        []
    )

    if not types:
        return None

    return types[0]


def get_secondary_type(pokemon):
    """
    Retorna o tipo secundário do Pokémon.

    Pokémon de apenas um tipo retornam None.
    """

    types = pokemon.get(
        "types",
        []
    )

    if len(types) < 2:
        return None

    return types[1]


def get_types(pokemon):
    """
    Retorna todos os tipos do Pokémon.
    """

    return pokemon.get(
        "types",
        []
    )


def shares_type(
    pokemon_a,
    pokemon_b
):
    """
    Verifica se os dois Pokémon possuem
    pelo menos um tipo em comum.
    """

    types_a = set(
        get_types(pokemon_a)
    )

    types_b = set(
        get_types(pokemon_b)
    )

    return bool(
        types_a & types_b
    )


def is_dual_type(pokemon):
    """
    Verifica se o Pokémon possui dois tipos.
    """

    return len(
        get_types(pokemon)
    ) == 2