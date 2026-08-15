import itertools

from core.rules import RULE_FUNCTIONS


# ============================================================
# VERIFICAR UMA LIGAÇÃO
# ============================================================

def check_connection(
    pokemon_left,
    pokemon_right,
    rule
):

    # Procura a função correspondente à regra.
    rule_function = RULE_FUNCTIONS.get(
        rule
    )


    # Se a regra não existir,
    # considera a ligação inválida.
    if rule_function is None:

        return False


    # Executa a regra.
    return rule_function(

        pokemon_left,

        pokemon_right

    )


# ============================================================
# VERIFICAR UMA ORDEM COMPLETA
# ============================================================

def check_order(
    pokemon_order,
    rules
):

    # Uma ordem de 6 Pokémon
    # possui exatamente 5 ligações.
    for i in range(5):

        pokemon_left = pokemon_order[i]

        pokemon_right = pokemon_order[i + 1]

        rule = rules[i]


        # Se qualquer ligação falhar,
        # a ordem inteira é inválida.
        if not check_connection(

            pokemon_left,

            pokemon_right,

            rule

        ):

            return False


    # Todas as 5 ligações são válidas.
    return True


# ============================================================
# RESOLVER
# ============================================================

def solve(
    pokemon_list,
    rules
):

    solutions = []


    # Testa todas as possíveis ordens.
    for permutation in itertools.permutations(

        pokemon_list

    ):

        # Verifica se essa ordem
        # respeita as 5 regras.
        if check_order(

            permutation,

            rules

        ):

            solutions.append(

                permutation

            )


    return solutions