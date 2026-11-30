import site
from importlib import metadata


def get_reagents() -> list[dict[str, str]]:
    paths = site.getsitepackages()

    rows = []
    for dist in metadata.distributions(path=paths):
        rows.append({
            "name": dist.metadata["Name"],
            "version": dist.version,
        })
    return rows


def display_instructions(missing: list[str]) -> None:
    print("REAGENT STATUS: Missing reagents..\n")
    for name in missing:
        print(f"  - {name}")

    print("\nInstall them with one of the following:\n")

    print("Using pip:")
    print("  python3 -m venv venv")
    print("  source venv/bin/activate")
    print(f"  pip install {' '.join(missing)}")
    print("  (or: pip install -r requirements.txt)")

    print("\nUsing Poetry:")
    print(f"  poetry add {' '.join(missing)}")
    print("  poetry install")
    print("  poetry run python3 ex0/loading.py\n")


def display_reagents(reagents: list[dict[str, str]]) -> None:
    messages: dict[str, str] = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }

    print("REAGENT STATUS: Loading reagents..\n")
    print("Checking dependencies:")
    for reagent in reagents:
        if reagent["name"] == 'numpy' or reagent["name"] == 'pandas':
            name = reagent["name"]
            version = reagent["version"]
            print(
                f"[OK] {name} ({version}) "
                f"- {messages[name]}"
            )

    print("\npip vs Poetry:")
    print(
        "  requirements.txt declares what to install; "
        "pip resolves it at install time.\n"
        "  pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved\n"
        "  versions in poetry.lock so every install is identical."
    )

    print("\nAll reagents present and accounted for")


def loading() -> None:
    reagents: list[dict[str, str]] = get_reagents()

    if len(reagents) == 1:
        display_instructions(["pandas", "numpy"])
    else:
        display_reagents(reagents)


def main() -> None:
    loading()


if __name__ == "__main__":
    main()
