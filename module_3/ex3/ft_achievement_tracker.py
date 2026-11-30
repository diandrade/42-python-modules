import random

achievements: set[str] = {
        'Crafting Genius', 'Strategist', 'World Savior',
        'Speed Runner', 'Survivor', 'Master Explorer',
        'Treasure Hunter', 'Unstoppable', 'First Steps',
        'Collector Supreme', 'Untouchable', 'Sharp Mind', 'Boss Slayer'
}
Player = tuple[str, set[str]]


def get_unique_achievements(player_name: str, player_achievements: set,
                            all_players: list[Player]) -> Player:
    other_players_achievements: set[str] = set()
    for other_name, other_achievements in all_players:
        if other_name != player_name:
            other_players_achievements = other_players_achievements.union(
                other_achievements)

    return player_name, player_achievements.difference(
        other_players_achievements)


def get_missing_achievements(player_name: str,
                             player_achievements: set) -> Player:
    return player_name, achievements.difference(player_achievements)


def display_info(players: list[Player]) -> None:
    common_achievements: set[str] = set(players[0][1])
    unique_achievements: list[Player] = list()
    missing_achievements: list[Player] = list()
    all_players_achievements: set[str] = set()

    print("=== Achievement Tracker System ===\n")

    for name, achievements in players:
        print(f"Player {name}: {achievements}")
        all_players_achievements = all_players_achievements.union(achievements)
        common_achievements = common_achievements.intersection(achievements)
        unique_achievements.append(
            get_unique_achievements(name, achievements, players)
        )
        missing_achievements.append(
            get_missing_achievements(name, achievements)
        )

    print(f"All distinct achievements: {all_players_achievements}")
    print(f"Common achievements: {common_achievements}\n")

    for name, achievements in unique_achievements:
        print(f"Only {name} has: {achievements}")

    print()

    for name, achievements in missing_achievements:
        print(f"{name} is missing: {achievements}")


def ft_achievement_tracker() -> None:
    players: list[Player] = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements()),
    ]

    display_info(players)


def gen_player_achievements() -> set[str]:
    qtd_of_achievements: int
    qtd_of_achievements = random.randint(5, 9)
    return set(random.choices(list(achievements), k=qtd_of_achievements))


def main() -> None:
    ft_achievement_tracker()


if __name__ == "__main__":
    main()
