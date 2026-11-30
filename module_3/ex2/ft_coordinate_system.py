import math

Position = tuple[float, float, float]


def parse_tuple_to_float(coordinates: list[str]) -> Position | None:
    try:
        x, y, z = (float(c) for c in coordinates)
    except (TypeError, ValueError) as e:
        print(f"Error on parameter: {e}")
        return None

    return (x, y, z)


def get_player_pos() -> Position:
    while True:
        player_input: str = input("Enter new coordinates as "
                                  "floats in format 'x,y,z': ")
        parts: list[str] = player_input.split(",")

        if len(parts) != 3:
            print("Invalid syntax")
            continue

        position: Position | None = parse_tuple_to_float(parts)
        if position is None:
            continue
        return position


def euclidean_distance(p1: Position, p2: Position) -> float:
    return math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2 + (p2[2]-p1[2])**2)


def ft_coordinate_system() -> None:
    first_pos: Position
    second_pos: Position
    center: Position = (0, 0, 0)
    result: float

    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    result = round(euclidean_distance(first_pos, center), 4)
    print(f"Got a first tuple {first_pos[0], first_pos[1], first_pos[2]}")
    print(f"It includes: X={first_pos[0]}, Y={first_pos[1]}, Z={first_pos[2]}")
    print(f"Distance to center: {result}\n")

    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    result = round(euclidean_distance(second_pos, first_pos), 4)
    print(f"Distance between 2 sets of coordinates: {result}")


def main() -> None:
    ft_coordinate_system()


if __name__ == "__main__":
    main()
