from pathlib import Path
import sys
import json

# Adiciona a pasta raiz do projeto ao caminho do Python
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.sprite_manager import ensure_all_sprites

with open(
    ROOT / "database" / "pokemon.json",
    "r",
    encoding="utf-8"
) as file:
    pokemon_list = json.load(file)

ensure_all_sprites(pokemon_list)