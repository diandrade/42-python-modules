import sys
import typing


def ft_ancient_text(args: list[str]) -> None:
    file: typing.IO = None
    file_path: str
    data: str

    if len(args) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        file_path = args[1]

        print("=== Cyber Archives Recovery ===")
        print(f"Acessing file '{file_path}'")

        try:
            file = open(file_path, 'r')
            data = file.read()
            print("---\n")
            print(f"{data}")
            print("\n---")
        except (FileNotFoundError, PermissionError) as e:
            print(f"Error opening file '{file_path}': {e}")
        finally:
            if file:
                file.close()
                print(f"File '{file_path}' closed.")


def main() -> None:
    ft_ancient_text(sys.argv)


if __name__ == "__main__":
    main()
