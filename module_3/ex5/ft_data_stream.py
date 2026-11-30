import random
import typing


Event = tuple[str, str]


def gen_event() -> typing.Generator[Event, None, None]:
    event: Event

    names: set[str] = {
        'charlie', 'dylan', 'alice', 'bob'
    }
    actions: set[str] = {
        'move', 'grab', 'use', 'swim', 'run', 'climb', 'release'
    }

    for _ in range(1000):
        event = random.choice(list(names)), random.choice(list(actions))
        yield (event)


def consume_events(events: list[Event]) -> typing.Generator[Event, None, None]:
    selected_event: Event

    while events:
        selected_event = random.choice(events)
        events.remove(selected_event)
        yield (selected_event)


def ft_data_stream() -> None:
    randomly_event: typing.Generator[Event, None, None]
    consumed_event: typing.Generator[Event, None, None]
    first_ten_events: list[Event] = []
    id: int = 0

    print("=== Game Data Stream Processor ===")

    randomly_event = gen_event()
    for name, action in randomly_event:
        print(f"Event {id} : Player {name} did action {action}")
        id += 1

    randomly_event = gen_event()
    for _ in range(10):
        first_ten_events += [next(randomly_event)]

    print("Built list of 10 events: ", end="")
    print(first_ten_events)

    consumed_event = consume_events(first_ten_events)
    for event in consumed_event:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {first_ten_events}")


def main() -> None:
    ft_data_stream()


if __name__ == "__main__":
    main()
