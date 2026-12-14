def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    allowed_ingredients: list = light_spell_allowed_ingredients()

    for allowed in allowed_ingredients:
        if allowed in ingredients:
            return "VALID"
    return "INVALID"
