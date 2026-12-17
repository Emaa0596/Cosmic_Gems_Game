from pathlib import Path

RUTA_BASE = Path(__file__).resolve().parent

# Recursos del juego
RUTA_SPRITES = RUTA_BASE / "assets"
RUTA_FONDOS = RUTA_SPRITES / "Fondos"
RUTA_SONIDOS = RUTA_SPRITES / "sonidos"
RUTA_ITEMS = RUTA_SPRITES / "items"
RUTA_BOTONES = RUTA_SPRITES / "botones"
RUTA_PLATAFORMAS = RUTA_SPRITES / "plataformas"
RUTA_FUENTES = RUTA_SPRITES / "fuentes"
RUTA_TRAMPAS = RUTA_SPRITES / "trampas"
RUTA_PERSONAJES = RUTA_SPRITES / "personajes"
RUTA_PROTAGONISTA = RUTA_PERSONAJES / "protagonista"

# Recursos de la interfaz
RUTA_INTERFAZ = RUTA_BASE / "interfaces"
RUTA_RECURSOS_UI = RUTA_INTERFAZ / "recursos"

def ruta_sprite(ruta: str) -> str:
    return str(RUTA_SPRITES / ruta.replace("\\", "/"))