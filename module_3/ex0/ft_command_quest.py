import sys


def ft_command_quest() -> None:
    args: list[str] = sys.argv
    counter: int = 1

    print("=== Command Quest ===")
    print(f"Program name: {args[0]}")

    if len(args) < 2:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(args) - 1}")
        for arg in args[1:]:
            print(f"Argument {counter}: {arg}")
            counter += 1
    print(f"Total arguments: {len(args)}\n")


def main() -> None:
    ft_command_quest()


if __name__ == "__main__":
    main()
