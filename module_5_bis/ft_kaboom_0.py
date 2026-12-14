from alchemy.grimoire.light_spellbook import light_spell_record


def main() -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    print(f"{light_spell_record("Fantasy", "Earth, wind and fire")}\n")


if __name__ == "__main__":
    main()
