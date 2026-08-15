import json
import streamlit as st

from core.solver import solve


# ============================================================
# CONFIGURAÇÃO
# ============================================================

st.set_page_config(
    page_title="PokeSort Solver",
    page_icon="🎮",
    layout="wide"
)


# ============================================================
# CARREGAR BANCO
# ============================================================

@st.cache_data
def load_pokemon():

    with open(
        "database/pokemon.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


pokemon_list = load_pokemon()


pokemon_by_name = {
    pokemon["name"]: pokemon
    for pokemon in pokemon_list
}


# ============================================================
# REGRAS
# ============================================================

rules = {

    "GER >": "NEWER_GENERATION",
    "GER =": "SAME_GENERATION",
    "GER <": "OLDER_GENERATION",

    "VENCE >": "SUPER_EFFECTIVE",
    "VENCE <": "NOT_SUPER_EFFECTIVE",

    "ESTÁGIO >": "MORE_EVOLVED",
    "ESTÁGIO =": "SAME_STAGE",
    "ESTÁGIO <": "LESS_EVOLVED",

    "TIPO =": "SHARES_TYPE",
    "COR =": "SHARES_COLOR"

}


rule_descriptions = {

    "GER >":
        "O Pokémon da esquerda é de uma geração posterior.",

    "GER =":
        "Os dois Pokémon são da mesma geração.",

    "GER <":
        "O Pokémon da esquerda é de uma geração anterior.",

    "VENCE >":
        "O tipo principal da esquerda é supereficaz contra o da direita.",

    "VENCE <":
        "O tipo principal da direita é supereficaz contra o da esquerda.",

    "ESTÁGIO >":
        "O Pokémon da esquerda é mais evoluído.",

    "ESTÁGIO =":
        "Os dois Pokémon estão no mesmo estágio.",

    "ESTÁGIO <":
        "O Pokémon da esquerda é menos evoluído.",

    "TIPO =":
        "Os dois Pokémon compartilham pelo menos um tipo.",

    "COR =":
        "Os dois Pokémon possuem a mesma cor."

}


rule_names = list(
    rules.keys()
)


# ============================================================
# TÍTULO
# ============================================================

st.title(
    "🎮 PokeSort Solver"
)

st.write(
    "Descubra a ordem correta dos 6 Pokémon "
    "usando as regras do desafio."
)


# ============================================================
# POKÉMON
# ============================================================

st.header(
    "1. Escolha os 6 Pokémon"
)


pokemon_names = [
    pokemon["name"]
    for pokemon in pokemon_list
]


selected_pokemon_names = []


for i in range(6):

    selected = st.selectbox(
        f"Pokémon {i + 1}",
        [""] + pokemon_names,
        key=f"pokemon_{i}"
    )

    selected_pokemon_names.append(
        selected
    )


# ============================================================
# CARTÕES
# ============================================================

selected_pokemon = [

    pokemon_by_name[name]

    for name in selected_pokemon_names

    if name
]


if selected_pokemon:

    st.subheader(
        "Pokémon selecionados"
    )

    card_columns = st.columns(
        len(selected_pokemon)
    )

    for index, pokemon in enumerate(
        selected_pokemon
    ):

        with card_columns[index]:

            sprite_path = (
                f"assets/sprites/"
                f"{pokemon['id']}.png"
            )

            try:

                st.image(
                    sprite_path,
                    width=100
                )

            except Exception:

                st.write(
                    "Sprite indisponível"
                )

            st.markdown(
                f"**#{pokemon['id']:03d} "
                f"{pokemon['name'].capitalize()}**"
            )

            types = " • ".join(
                pokemon["types"]
            )

            st.write(
                types.capitalize()
            )

            st.caption(
                f"Geração {pokemon['generation']} "
                f"• Estágio {pokemon['stage']}"
            )

            st.caption(
                f"Cor: {pokemon['color']}"
            )


# ============================================================
# REGRAS
# ============================================================

st.header(
    "2. Escolha as 5 regras"
)


selected_rule_names = []


for i in range(5):

    selected_rule = st.selectbox(
        f"Regra {i + 1}",
        rule_names,
        key=f"rule_{i}"
    )

    selected_rule_names.append(
        selected_rule
    )

    st.caption(
        rule_descriptions[
            selected_rule
        ]
    )


# ============================================================
# RESOLVER
# ============================================================

st.header(
    "3. Resolver"
)


if st.button(
    "🔍 RESOLVER",
    type="primary"
):

    if "" in selected_pokemon_names:

        st.error(
            "Selecione os 6 Pokémon."
        )

    elif len(
        set(selected_pokemon_names)
    ) != 6:

        st.error(
            "Você não pode selecionar "
            "o mesmo Pokémon duas vezes."
        )

    else:

        pokemon_data = [

            pokemon_by_name[name]

            for name in selected_pokemon_names

        ]

        selected_rules = [

            rules[rule]

            for rule in selected_rule_names

        ]

        solutions = solve(
            pokemon_data,
            selected_rules
        )

        st.session_state[
            "solutions"
        ] = solutions

        st.session_state[
            "solution_rule_names"
        ] = selected_rule_names


# ============================================================
# RESULTADO
# ============================================================

if "solutions" in st.session_state:

    solutions = st.session_state[
        "solutions"
    ]

    solution_rule_names = st.session_state[
        "solution_rule_names"
    ]

    st.header(
        "4. Resultado"
    )

    if not solutions:

        st.error(
            "❌ Nenhuma solução encontrada."
        )

    else:

        st.success(
            f"✅ {len(solutions)} "
            f"solução(ões) encontrada(s)!"
        )

        for solution_index, solution in enumerate(
            solutions,
            start=1
        ):

            st.subheader(
                f"Solução {solution_index}"
            )

            for position, pokemon in enumerate(
                solution,
                start=1
            ):

                st.write(
                    f"**{position}.** "
                    f"{pokemon['name'].capitalize()}"
                )

            st.write(
                "#### Ligações"
            )

            for i in range(5):

                left = solution[i]

                right = solution[i + 1]

                rule_name = solution_rule_names[i]

                st.write(
                    f"**{i + 1}. "
                    f"{left['name'].capitalize()} "
                    f"→ "
                    f"{right['name'].capitalize()}**"
                )

                st.caption(
                    f"Regra: {rule_name} — "
                    f"{rule_descriptions[rule_name]}"
                )