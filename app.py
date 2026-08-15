import tkinter as tk
from tkinter import messagebox
import json

from core.solver import solve
from core.constants import (
    APP_NAME,
    VERSION,
    WINDOW_WIDTH,
    WINDOW_HEIGHT
)

from gui.pokemon_selector import PokemonSearch
from gui.pokemon_card import PokemonCard


# ============================================================
# CARREGAR BANCO DE DADOS
# ============================================================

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


# ============================================================
# DESCRIÇÕES DAS REGRAS
# ============================================================

rule_descriptions = {

    "GER >":
        "O Pokémon da esquerda é de uma geração posterior ao da direita.",

    "GER =":
        "Os dois Pokémon são da mesma geração.",

    "GER <":
        "O Pokémon da esquerda é de uma geração anterior ao da direita.",

    "VENCE >":
        "O tipo principal do Pokémon da esquerda é supereficaz contra o da direita.",

    "VENCE <":
        "O tipo principal do Pokémon da direita é supereficaz contra o da esquerda.",

    "ESTÁGIO >":
        "O Pokémon da esquerda é mais evoluído que o da direita.",

    "ESTÁGIO =":
        "Os dois Pokémon estão no mesmo estágio evolutivo.",

    "ESTÁGIO <":
        "O Pokémon da esquerda é menos evoluído que o da direita.",

    "TIPO =":
        "Os dois Pokémon compartilham pelo menos um tipo.",

    "COR =":
        "Os dois Pokémon compartilham a mesma cor."

}


rule_names = list(
    rules.keys()
)


# ============================================================
# JANELA PRINCIPAL
# ============================================================

root = tk.Tk()

root.title(
    f"{APP_NAME}  v{VERSION}"
)

root.geometry(
    f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
)


# ============================================================
# TÍTULO
# ============================================================

title_label = tk.Label(
    root,
    text="POKESORT SOLVER",
    font=(
        "Arial",
        24,
        "bold"
    )
)

title_label.pack(
    pady=(20, 5)
)


subtitle_label = tk.Label(
    root,
    text=(
        "Selecione os 6 Pokémon e as 5 regras "
        "para descobrir a ordem correta."
    ),
    font=(
        "Arial",
        11
    )
)

subtitle_label.pack(
    pady=(0, 15)
)


# ============================================================
# ÁREA DOS POKÉMON
# ============================================================

pokemon_frame = tk.LabelFrame(
    root,
    text="1. Pokémon",
    font=(
        "Arial",
        12,
        "bold"
    ),
    padx=15,
    pady=10
)

pokemon_frame.pack(
    padx=30,
    pady=10,
    fill="x"
)


pokemon_searches = []
pokemon_cards = []


# ============================================================
# ATUALIZAR CARTÃO
# ============================================================

def update_pokemon_card(
    index,
    pokemon
):

    card = pokemon_cards[index]

    if pokemon is None:

        card.clear()

        return

    card.show_pokemon(
        pokemon
    )


# ============================================================
# CRIAR SELETORES E CARTÕES
# ============================================================

for i in range(6):

    search = PokemonSearch(
        pokemon_frame,
        f"Pokémon {i + 1}",
        pokemon_list
    )

    card = PokemonCard(
        pokemon_frame
    )

    pokemon_searches.append(
        search
    )

    pokemon_cards.append(
        card
    )

    # Cada seletor avisa diretamente o seu cartão
    search.on_select = (
        lambda pokemon, index=i:
        update_pokemon_card(
            index,
            pokemon
        )
    )


# ============================================================
# ÁREA DAS REGRAS
# ============================================================

rules_frame = tk.LabelFrame(
    root,
    text="2. Regras",
    font=(
        "Arial",
        12,
        "bold"
    ),
    padx=15,
    pady=10
)

rules_frame.pack(
    padx=30,
    pady=10,
    fill="x"
)


rule_vars = []


for i in range(5):

    row = tk.Frame(
        rules_frame
    )

    row.pack(
        fill="x",
        pady=5
    )

    label = tk.Label(
        row,
        text=f"Regra {i + 1}:",
        width=12,
        anchor="w",
        font=(
            "Arial",
            10,
            "bold"
        )
    )

    label.pack(
        side="left"
    )

    variable = tk.StringVar()

    rule_vars.append(
        variable
    )

    menu = tk.OptionMenu(
        row,
        variable,
        *rule_names
    )

    menu.config(
        width=18,
        font=(
            "Arial",
            10
        )
    )

    menu.pack(
        side="left",
        padx=5
    )

    description_label = tk.Label(
        row,
        text="",
        font=(
            "Arial",
            9
        ),
        anchor="w",
        justify="left",
        wraplength=500
    )

    description_label.pack(
        side="left",
        padx=10
    )

    def update_description(
        *args,
        var=variable,
        label=description_label
    ):

        selected_rule = var.get()

        if selected_rule:

            label.config(
                text=rule_descriptions[
                    selected_rule
                ]
            )

        else:

            label.config(
                text=""
            )

    variable.trace_add(
        "write",
        update_description
    )


# ============================================================
# LIMPAR TUDO
# ============================================================

def clear_all():

    for search in pokemon_searches:

        search.clear()

    for card in pokemon_cards:

        card.clear()

    for variable in rule_vars:

        variable.set("")

    result_text.delete(
        "1.0",
        tk.END
    )

    pokemon_searches[0].entry.focus_set()


# ============================================================
# RESOLVER
# ============================================================

def solve_puzzle():

    selected_pokemon_names = [

        search.get_selected_pokemon()

        for search in pokemon_searches

    ]

    if any(
        pokemon is None
        for pokemon in selected_pokemon_names
    ):

        messagebox.showwarning(
            "Atenção",
            "Selecione os 6 Pokémon."
        )

        return

    if len(
        set(selected_pokemon_names)
    ) != 6:

        messagebox.showwarning(
            "Atenção",
            "Você não pode selecionar "
            "o mesmo Pokémon duas vezes."
        )

        return

    selected_rule_names = [

        variable.get()

        for variable in rule_vars

    ]

    if any(
        rule == ""
        for rule in selected_rule_names
    ):

        messagebox.showwarning(
            "Atenção",
            "Selecione as 5 regras."
        )

        return

    selected_pokemon = [

        pokemon_by_name[name]

        for name in selected_pokemon_names

    ]

    selected_rules = [

        rules[rule]

        for rule in selected_rule_names

    ]

    solutions = solve(
        selected_pokemon,
        selected_rules
    )

    result_text.delete(
        "1.0",
        tk.END
    )

    if len(solutions) == 0:

        result_text.insert(
            tk.END,
            "❌ NENHUMA SOLUÇÃO ENCONTRADA\n\n"
            "Verifique se os Pokémon e as regras "
            "foram selecionados corretamente."
        )

        return

    if len(solutions) == 1:

        result_text.insert(
            tk.END,
            "✅ SOLUÇÃO ENCONTRADA!\n\n"
        )

    else:

        result_text.insert(
            tk.END,
            f"⚠️ {len(solutions)} "
            f"SOLUÇÕES ENCONTRADAS!\n\n"
        )

    for index, solution in enumerate(
        solutions,
        start=1
    ):

        result_text.insert(
            tk.END,
            f"SOLUÇÃO {index}\n"
        )

        result_text.insert(
            tk.END,
            "─" * 50 + "\n"
        )

        for position, pokemon in enumerate(
            solution,
            start=1
        ):

            result_text.insert(
                tk.END,
                f"{position}. "
                f"{pokemon['name'].capitalize()}\n"
            )

        result_text.insert(
            tk.END,
            "\nLIGAÇÕES:\n\n"
        )

        for i in range(5):

            left_pokemon = solution[i]

            right_pokemon = solution[i + 1]

            rule_name = selected_rule_names[i]

            rule_description = (
                rule_descriptions[
                    rule_name
                ]
            )

            result_text.insert(
                tk.END,
                f"{i + 1}. "
                f"{left_pokemon['name'].capitalize()} "
                f"→ "
                f"{right_pokemon['name'].capitalize()}\n"
            )

            result_text.insert(
                tk.END,
                f"   Regra: {rule_name}\n"
            )

            result_text.insert(
                tk.END,
                f"   {rule_description}\n\n"
            )


# ============================================================
# BOTÕES
# ============================================================

buttons_frame = tk.Frame(
    root
)

buttons_frame.pack(
    pady=15
)


solve_button = tk.Button(
    buttons_frame,
    text="🔍 RESOLVER",
    command=solve_puzzle,
    font=(
        "Arial",
        14,
        "bold"
    ),
    padx=40,
    pady=10
)

solve_button.pack(
    side="left",
    padx=10
)


clear_button = tk.Button(
    buttons_frame,
    text="🧹 LIMPAR TUDO",
    command=clear_all,
    font=(
        "Arial",
        12,
        "bold"
    ),
    padx=25,
    pady=10
)

clear_button.pack(
    side="left",
    padx=10
)


# ============================================================
# RESULTADO
# ============================================================

result_frame = tk.LabelFrame(
    root,
    text="3. Resultado",
    font=(
        "Arial",
        12,
        "bold"
    ),
    padx=10,
    pady=10
)

result_frame.pack(
    padx=30,
    pady=10,
    fill="both",
    expand=True
)


result_text = tk.Text(
    result_frame,
    height=12,
    font=(
        "Arial",
        11
    ),
    wrap="word"
)

result_text.pack(
    fill="both",
    expand=True
)


# ============================================================
# INICIAR
# ============================================================

root.mainloop()