import tkinter as tk


class PokemonSearch:

    def __init__(
        self,
        parent,
        position,
        pokemon_list
    ):

        self.position = position
        self.pokemon_list = pokemon_list

        self.selected_pokemon = None
        self.matches = []
        self.updating_selection = False

        self.frame = tk.Frame(
            parent
        )

        self.frame.pack(
            fill="x",
            pady=4
        )

        self.label = tk.Label(
            self.frame,
            text=f"{position}:",
            width=12,
            anchor="w",
            font=(
                "Arial",
                10
            )
        )

        self.label.pack(
            side="left"
        )

        self.search_var = tk.StringVar()

        self.entry = tk.Entry(
            self.frame,
            textvariable=self.search_var,
            font=(
                "Arial",
                11
            ),
            width=40
        )

        self.entry.pack(
            side="left",
            padx=5
        )

        self.listbox = tk.Listbox(
            parent,
            height=5,
            font=(
                "Arial",
                10
            )
        )

        self.search_var.trace_add(
            "write",
            self.update_results
        )

        self.entry.bind(
            "<Down>",
            self.move_to_list
        )

        self.entry.bind(
            "<Return>",
            self.select_first_result
        )

        self.listbox.bind(
            "<Return>",
            self.select_pokemon
        )

        self.listbox.bind(
            "<Double-Button-1>",
            self.select_pokemon
        )

    # ========================================================
    # ATUALIZAR RESULTADOS
    # ========================================================

    def update_results(
        self,
        *args
    ):

        if self.updating_selection:
            return

        search_text = (
            self.search_var
            .get()
            .lower()
            .strip()
        )

        if search_text == "":

            self.listbox.pack_forget()

            self.selected_pokemon = None
            self.matches = []

            return

        self.selected_pokemon = None

        self.matches = [

            pokemon

            for pokemon in self.pokemon_list

            if search_text
            in pokemon["name"].lower()

        ]

        self.listbox.delete(
            0,
            tk.END
        )

        for pokemon in self.matches:

            pokedex_number = pokemon["id"]

            name = pokemon["name"].capitalize()

            generation = pokemon["generation"]

            display_text = (

                f"#{pokedex_number:03d}  "
                f"{name}  "
                f"• Geração {generation}"

            )

            self.listbox.insert(
                tk.END,
                display_text
            )

        if self.matches:

            self.listbox.pack(
                fill="x",
                padx=17,
                pady=(0, 4)
            )

        else:

            self.listbox.pack_forget()

    # ========================================================
    # SELECIONAR PRIMEIRO RESULTADO
    # ========================================================

    def select_first_result(
        self,
        event=None
    ):

        if not self.matches:
            return "break"

        self.listbox.selection_clear(
            0,
            tk.END
        )

        self.listbox.selection_set(
            0
        )

        self.select_pokemon()

        return "break"

    # ========================================================
    # SELECIONAR POKÉMON
    # ========================================================

    def select_pokemon(
        self,
        event=None
    ):

        selection = (
            self.listbox.curselection()
        )

        if not selection:
            return "break"

        pokemon = self.matches[
            selection[0]
        ]

        pokemon_name = pokemon["name"]

        display_name = (
            pokemon["name"].capitalize()
        )

        self.selected_pokemon = (
            pokemon_name
        )

        self.updating_selection = True

        self.search_var.set(
            display_name
        )

        self.updating_selection = False

        self.listbox.pack_forget()

        # ----------------------------------------------------
        # AVISAR A INTERFACE QUE UM POKÉMON FOI SELECIONADO
        # ----------------------------------------------------

        if hasattr(
            self,
            "on_select"
        ) and self.on_select:

            self.on_select(
                pokemon
            )

        return "break"

    # ========================================================
    # SETA PARA BAIXO
    # ========================================================

    def move_to_list(
        self,
        event=None
    ):

        if self.listbox.size() > 0:

            self.listbox.focus_set()

            self.listbox.selection_clear(
                0,
                tk.END
            )

            self.listbox.selection_set(
                0
            )

            return "break"

    # ========================================================
    # OBTER POKÉMON SELECIONADO
    # ========================================================

    def get_selected_pokemon(
        self
    ):

        return self.selected_pokemon

    # ========================================================
    # LIMPAR
    # ========================================================

    def clear(
        self
    ):

        self.updating_selection = True

        self.search_var.set(
            ""
        )

        self.updating_selection = False

        self.selected_pokemon = None
        self.matches = []

        self.listbox.pack_forget()

        if hasattr(
            self,
            "on_select"
        ) and self.on_select:

            self.on_select(
                None
            )