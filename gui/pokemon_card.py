import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk


class PokemonCard:

    # ========================================================
    # CORES DOS TIPOS
    # ========================================================

    TYPE_COLORS = {

        "normal": "#A8A77A",
        "fire": "#EE8130",
        "water": "#6390F0",
        "electric": "#F7D02C",
        "grass": "#7AC74C",
        "ice": "#96D9D6",
        "fighting": "#C22E28",
        "poison": "#A33EA1",
        "ground": "#E2BF65",
        "flying": "#A98FF3",
        "psychic": "#F95587",
        "bug": "#A6B91A",
        "rock": "#B6A136",
        "ghost": "#735797",
        "dragon": "#6F35FC",
        "dark": "#705746",
        "steel": "#B7B7CE",
        "fairy": "#D685AD"

    }

    # ========================================================
    # CORES OFICIAIS DOS POKÉMON
    # ========================================================

    POKEMON_COLORS = {

        "black": "Preto",
        "blue": "Azul",
        "brown": "Marrom",
        "gray": "Cinza",
        "green": "Verde",
        "pink": "Rosa",
        "purple": "Roxo",
        "red": "Vermelho",
        "white": "Branco",
        "yellow": "Amarelo"

    }

    # ========================================================
    # CONSTRUTOR
    # ========================================================

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(
            parent,
            relief="groove",
            borderwidth=2,
            padx=10,
            pady=10
        )

        # ----------------------------------------------------
        # SPRITE
        # ----------------------------------------------------

        self.sprite_label = tk.Label(
            self.frame
        )

        self.sprite_label.pack()

        # ----------------------------------------------------
        # NOME
        # ----------------------------------------------------

        self.name_label = tk.Label(
            self.frame,
            font=(
                "Arial",
                12,
                "bold"
            )
        )

        self.name_label.pack(
            pady=(5, 0)
        )

        # ----------------------------------------------------
        # TIPOS
        # ----------------------------------------------------

        self.types_frame = tk.Frame(
            self.frame
        )

        self.types_frame.pack(
            pady=(5, 0)
        )

        # ----------------------------------------------------
        # INFORMAÇÕES
        # ----------------------------------------------------

        self.info_label = tk.Label(
            self.frame,
            font=(
                "Arial",
                9
            )
        )

        self.info_label.pack(
            pady=(5, 0)
        )

        # ----------------------------------------------------
        # COR OFICIAL
        # ----------------------------------------------------

        self.color_label = tk.Label(
            self.frame,
            font=(
                "Arial",
                9
            )
        )

        self.color_label.pack(
            pady=(2, 0)
        )

        self.current_image = None

    # ========================================================
    # MOSTRAR POKÉMON
    # ========================================================

    def show_pokemon(
        self,
        pokemon
    ):

        if pokemon is None:

            self.clear()

            return

        # ----------------------------------------------------
        # DADOS
        # ----------------------------------------------------

        pokemon_id = pokemon["id"]

        name = pokemon["name"].capitalize()

        generation = pokemon.get(
            "generation",
            "?"
        )

        stage = pokemon.get(
            "stage",
            "?"
        )

        types = pokemon.get(
            "types",
            []
        )

        color = pokemon.get(
            "color",
            "?"
        )

        # ----------------------------------------------------
        # SPRITE
        # ----------------------------------------------------

        sprite_path = (
            Path("assets")
            / "sprites"
            / f"{pokemon_id}.png"
        )

        if sprite_path.exists():

            try:

                image = Image.open(
                    sprite_path
                )

                image = image.resize(
                    (120, 120),
                    Image.Resampling.NEAREST
                )

                self.current_image = (
                    ImageTk.PhotoImage(
                        image
                    )
                )

                self.sprite_label.config(
                    image=self.current_image
                )

            except Exception:

                self.sprite_label.config(
                    image=""
                )

        else:

            self.sprite_label.config(
                image=""
            )

        # ----------------------------------------------------
        # NOME
        # ----------------------------------------------------

        self.name_label.config(
            text=(
                f"#{pokemon_id:03d} "
                f"{name}"
            )
        )

        # ----------------------------------------------------
        # LIMPAR TIPOS ANTERIORES
        # ----------------------------------------------------

        for widget in self.types_frame.winfo_children():

            widget.destroy()

        # ----------------------------------------------------
        # MOSTRAR TIPOS
        # ----------------------------------------------------

        for pokemon_type in types:

            type_name = (
                pokemon_type.lower()
            )

            display_name = (
                pokemon_type.upper()
            )

            background = (
                self.TYPE_COLORS.get(
                    type_name,
                    "#777777"
                )
            )

            type_label = tk.Label(

                self.types_frame,

                text=display_name,

                bg=background,

                fg="white",

                font=(
                    "Arial",
                    9,
                    "bold"
                ),

                padx=10,

                pady=3

            )

            type_label.pack(
                side="left",
                padx=3
            )

        # ----------------------------------------------------
        # GERAÇÃO E ESTÁGIO
        # ----------------------------------------------------

        self.info_label.config(

            text=(

                f"Geração {generation}"

                f"  •  "

                f"Estágio {stage}"

            )

        )

        # ----------------------------------------------------
        # COR OFICIAL
        # ----------------------------------------------------

        color_name = (
            self.POKEMON_COLORS.get(
                str(color).lower(),
                str(color).capitalize()
            )
        )

        self.color_label.config(

            text=(
                f"Cor: {color_name}"
            )

        )

        # ----------------------------------------------------
        # MOSTRAR CARTÃO
        # ----------------------------------------------------

        self.frame.pack(
            side="left",
            padx=5,
            pady=5
        )

    # ========================================================
    # LIMPAR
    # ========================================================

    def clear(self):

        self.current_image = None

        self.sprite_label.config(
            image=""
        )

        self.name_label.config(
            text=""
        )

        self.info_label.config(
            text=""
        )

        self.color_label.config(
            text=""
        )

        for widget in self.types_frame.winfo_children():

            widget.destroy()

        self.frame.pack_forget()