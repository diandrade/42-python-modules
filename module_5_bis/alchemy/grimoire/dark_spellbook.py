from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list:
    return ["bats", "frogs", "arsenic", "eye-ball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    return (
        f"Testing record dark spell: Spell recorded: "
        f"{spell_name} ({ingredients} - {validate_ingredients(ingredients)})"
    )
