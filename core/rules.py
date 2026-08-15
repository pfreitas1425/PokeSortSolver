import json

from core.type_system import (
    get_primary_type,
    shares_type
)


# ============================================================
# TABELA DE EFETIVIDADE
# ============================================================

with open(
    "database/type_chart.json",
    "r",
    encoding="utf-8"
) as file:

    TYPE_CHART = json.load(file)


# ============================================================
# GERAÇÃO
# ============================================================

def newer_generation(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["generation"]
        >
        pokemon_right["generation"]
    )


def same_generation(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["generation"]
        ==
        pokemon_right["generation"]
    )


def older_generation(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["generation"]
        <
        pokemon_right["generation"]
    )


# ============================================================
# ESTÁGIO EVOLUTIVO
# ============================================================

def more_evolved(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["stage"]
        >
        pokemon_right["stage"]
    )


def same_stage(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["stage"]
        ==
        pokemon_right["stage"]
    )


def less_evolved(
    pokemon_left,
    pokemon_right
):

    return (
        pokemon_left["stage"]
        <
        pokemon_right["stage"]
    )


# ============================================================
# VANTAGEM DE TIPO
# ============================================================

def super_effective(
    pokemon_left,
    pokemon_right
):

    # SOMENTE o tipo principal do Pokémon
    # da esquerda é usado para atacar.
    attacking_type = get_primary_type(
        pokemon_left
    )

    if attacking_type is None:
        return False

    # Os tipos do Pokémon da direita
    # são considerados na defesa.
    defending_types = pokemon_right.get(
        "types",
        []
    )

    for defending_type in defending_types:

        multiplier = (
            TYPE_CHART
            .get(
                attacking_type,
                {}
            )
            .get(
                defending_type,
                1
            )
        )

        if multiplier > 1:

            return True

    return False


def not_super_effective(
    pokemon_left,
    pokemon_right
):

    # VENCE <:
    # o tipo principal da direita
    # vence o da esquerda.

    return super_effective(
        pokemon_right,
        pokemon_left
    )


# ============================================================
# TIPO COMPARTILHADO
# ============================================================

def shared_type(
    pokemon_left,
    pokemon_right
):

    return shares_type(
        pokemon_left,
        pokemon_right
    )


# ============================================================
# COR COMPARTILHADA
# ============================================================

def shares_color(
    pokemon_left,
    pokemon_right
):

    left_color = pokemon_left.get(
        "color"
    )

    right_color = pokemon_right.get(
        "color"
    )

    if not left_color or not right_color:
        return False

    return (
        left_color
        ==
        right_color
    )


# ============================================================
# TODAS AS REGRAS
# ============================================================

RULE_FUNCTIONS = {

    "NEWER_GENERATION":
        newer_generation,

    "SAME_GENERATION":
        same_generation,

    "OLDER_GENERATION":
        older_generation,

    "MORE_EVOLVED":
        more_evolved,

    "SAME_STAGE":
        same_stage,

    "LESS_EVOLVED":
        less_evolved,

    "SUPER_EFFECTIVE":
        super_effective,

    "NOT_SUPER_EFFECTIVE":
        not_super_effective,

    "SHARES_TYPE":
        shared_type,

    "SHARES_COLOR":
        shares_color

}