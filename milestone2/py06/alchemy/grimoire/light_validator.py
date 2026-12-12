import .light_spellbook


def validate_ingredients(ingredients: str) -> str:
    allowed_ings: list[str] = light_spell_allowed_ingredients()
    for ing in allowed_ings:
        if allowed_ing in ingredients
    
