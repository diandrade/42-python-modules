import random


def display_info(
    original: set[str],
    capitalized: set[str],
    already: set[str],
    scores: dict[str, int],
    average: float,
    above: dict[str, int],
) -> None:
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {original}")
    print(f"New list with all names capitalized: {capitalized}")
    print(f"New list of capitalized names only: {already}\n")
    print(f"Score dict: {scores}")
    print(f"Score average is {average}")
    print(f"High scores: {above}")


def ft_data_alchemist() -> None:
    names_to_capitalize: set[str] = {
        'Alice', 'bob', 'Charlie', 'dylan', 'Emma',
        'Gregory', 'john', 'kevin', 'Liam'
    }

    capitalized_names: set[str] = {
        name.capitalize() for name in names_to_capitalize
    }

    already_capitalized: set[str] = {
        name for name in names_to_capitalize
        if name == name.capitalize()
    }

    player_scores: dict[str, int] = {
        name: random.randint(0, 1000) for name in capitalized_names
    }

    score_average: float = round(
        sum(player_scores.values()) / len(player_scores), 2
    )

    above_average_scores: dict[str, int] = {
        name: score for name, score in player_scores.items()
        if score > score_average
    }

    display_info(
        original=names_to_capitalize,
        capitalized=capitalized_names,
        already=already_capitalized,
        scores=player_scores,
        average=score_average,
        above=above_average_scores,
    )


def main() -> None:
    ft_data_alchemist()


if __name__ == "__main__":
    main()
