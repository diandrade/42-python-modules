import sys
import typing


def recover_archive(file_path: str) -> str | None:
    file: typing.IO = None
    data: str = None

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
            print(f"File '{file_path}' closed.\n")

    return data


def add_archive_marker(data: str) -> None:
    data = "\n".join(line + "#" for line in data.splitlines())
    new_file_name: str

    print("Transform data:")
    print("---\n")
    print(f"{data}")
    print("\n---")

    new_file_name = input("Enter new file name (or empty): ")
    try:
        with open(new_file_name, "w") as file:
            file.write(data)
            print(f"Saving data to '{new_file_name}'")
    except FileNotFoundError:
        return
    print(f"Data saved in file '{new_file_name}'.\n")


def ft_ancient_creation(args: list[str]) -> None:
    file_path: str
    data: str

    if len(args) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")

        file_path = args[1]
        data = recover_archive(file_path)

        if data:
            add_archive_marker(data)
        else:
            return


def main() -> None:
    ft_ancient_creation(sys.argv)


if __name__ == "__main__":
    main()
