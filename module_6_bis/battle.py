from ex3.factories import CreatureFactory, FlameFactory
from ex3.factories import TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())


def test_battle(first: CreatureFactory, second: CreatureFactory) -> None:
    print("Testing battle")
    one = first.create_base()
    two = second.create_base()
    print(one.describe())
    print("vs.")
    print(two.describe())
    print("fight!")
    print(one.attack())
    print(two.attack())


def battle() -> None:
    flame = FlameFactory()
    shifter = TransformCreatureFactory()
    test_factory(flame)
    print()
    test_factory(shifter)
    print()
    test_battle(flame, shifter)


if __name__ == "__main__":
    battle()
