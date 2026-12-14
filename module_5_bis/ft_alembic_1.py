from alchemy.elements import create_air


def main() -> None:
    print("=== Alembic 1 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    print(f"Testing create_air: {create_air()}")
    print("Now show that not all functions can be reached")
    print("This will raise an exception")
    print("Testing the hidden create_earth: ", end="")
    print(create_earth())  # noqa: F821


if __name__ == "__main__":
    main()
