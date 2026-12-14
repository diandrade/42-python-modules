from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    return (
        f"Testing record light spell: Spell recorded: "
        f"{spell_name} ({ingredients} - {validate_ingredients(ingredients)})"
    )
