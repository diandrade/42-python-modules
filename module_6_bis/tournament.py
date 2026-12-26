from ex3 import Creature, CreatureFactory, FlameFactory
from ex3 import TransformCreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    fighters: list[tuple[Creature, BattleStrategy]] = [
        (factory.create_base(), strategy)
        for factory, strategy in opponents
    ]
    labels = [
        f"({creature.name}+"
        f"{type(strategy).__name__.removesuffix('Strategy')})"
        for creature, strategy in fighters
    ]
    print(f" [ {', '.join(labels)} ]")
    print("*** Tournament ***")
    print(f"{len(fighters)} opponents involved")

    for index, (first, first_strategy) in enumerate(fighters):
        for second, second_strategy in fighters[index + 1:]:
            print("\n* Battle *")
            print(first.describe())
            print(" vs.")
            print(second.describe())
            print(" now fight!")
            try:
                first_strategy.act(first)
                second_strategy.act(second)
            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    battle([(flame, normal), (transform, aggressive)])

    print("\nTournament 1 (error)")
    battle([(transform, aggressive), (flame, aggressive)])


if __name__ == "__main__":
    main()
