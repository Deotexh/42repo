from .. import elements, potions
from elements import create_fire


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to Gold: "
            + f"brew '{elements.create_air()}' and "
            + f"'{potions.strength_potion()}' mixed with '{create_fire()}'")
