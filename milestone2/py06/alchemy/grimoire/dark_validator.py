from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed_ings: list[str] = dark_spell_allowed_ingredients()
    for allowed_ing in allowed_ings:
        if (allowed_ing.casefold() in ingredients.casefold()):
            return (ingredients + " - VALID")
    return (ingredients + " - INVALID")
