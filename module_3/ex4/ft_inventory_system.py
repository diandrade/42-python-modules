import sys

Item = dict[str, int]


def parse_args(args: list[str], inventory: Item) -> None:
    for arg in args[1:]:
        try:
            name, raw_quantity = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        try:
            quantity: int = int(raw_quantity)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue

        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue

        inventory[name] = quantity


def display_item_percentages(inventory: Item, total: int) -> None:
    most_abundant: tuple[str, int] | None = None
    least_abundant: tuple[str, int] | None = None

    for name, quantity in inventory.items():
        if most_abundant is None or quantity > most_abundant[1]:
            most_abundant = (name, quantity)
        if least_abundant is None or quantity < least_abundant[1]:
            least_abundant = (name, quantity)
        print(f"Item {name} represents {quantity / total:.1%}")

    if most_abundant is None or least_abundant is None:
        return

    print(f"Item most abundant: {most_abundant[0]} "
          f"with quantity {most_abundant[1]}")
    print(f"Item least abundant: {least_abundant[0]} "
          f"with quantity {least_abundant[1]}")


def ft_inventory_system(args: list[str]) -> None:
    inventory: Item = {}
    total: int

    print("=== Display System Analysis ===")
    parse_args(args, inventory)

    total = sum(inventory.values())
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory)} "
          f"items: {total}")
    display_item_percentages(inventory, total)
    inventory['magic_item'] = 1
    print(f"Updated inventory {inventory}")


def main() -> None:
    ft_inventory_system(sys.argv)


if __name__ == "__main__":
    main()
