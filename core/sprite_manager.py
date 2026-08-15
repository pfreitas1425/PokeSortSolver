from pathlib import Path
import requests


SPRITES_FOLDER = Path("assets/sprites")

SPRITES_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)


def sprite_path(pokemon_id: int):

    return SPRITES_FOLDER / f"{pokemon_id}.png"


def download_sprite(pokemon_id: int):

    file_path = sprite_path(pokemon_id)

    if file_path.exists():

        return file_path

    url = (
        "https://raw.githubusercontent.com/"
        "PokeAPI/sprites/master/sprites/pokemon/"
        f"{pokemon_id}.png"
    )

    response = requests.get(
        url,
        timeout=30
    )

    response.raise_for_status()

    with open(file_path, "wb") as file:

        file.write(response.content)

    return file_path


def ensure_all_sprites(pokemon_list):

    total = len(pokemon_list)

    for index, pokemon in enumerate(
        pokemon_list,
        start=1
    ):

        print(
            f"Sprite {index}/{total}: "
            f"{pokemon['name']}"
        )

        download_sprite(
            pokemon["id"]
        )

    print()

    print("Todos os sprites foram baixados.")