from abc import ABC, abstractmethod
from typing import Any


class ValidationError(Exception):
    def __init__(self, message: str = "Unknown validation error") -> None:
        super().__init__(message)


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._rank: int = 0
        self._data: list[tuple[int, str]] = []

    @property
    def total(self) -> int:
        return self._rank

    @property
    def remaining(self) -> int:
        return len(self._data)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def _store(self, data: Any) -> None:
        items = data if isinstance(data, list) else [data]
        for item in items:
            self._data.append((self._rank, str(item)))
            self._rank += 1

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data to output")
        return self._data.pop(0)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        items = data if isinstance(data, list) else [data]
        return all(type(item) in (int, float) for item in items)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValidationError("Improper numeric data")
        self._store(data)


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        items = data if isinstance(data, list) else [data]
        return all(type(item) is str for item in items)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValidationError("Improper text data")
        self._store(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        items = data if isinstance(data, list) else [data]
        return all(
            type(item) is dict
            and type(item.get("log_level")) is str
            and type(item.get("log_message")) is str
            for item in items
        )

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValidationError("Improper log data")
        items = data if isinstance(data, list) else [data]
        self._store([f"{i['log_level']}: {i['log_message']}" for i in items])


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            for proc in self._processors:
                if proc.validate(element):
                    proc.ingest(element)
                    break
            else:
                print("DataStream error - Can't process element in stream: "
                      f"{element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(f"{type(proc).__name__.replace('Processor', ' Processor')}: "
                  f"total {proc.total} items "
                  f"processed, remaining {proc.remaining} on processor")


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    stream = DataStream()
    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    numeric = NumericProcessor()
    stream.register_processor(numeric)
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    consumers: list[tuple[DataProcessor, int]] = [
        (numeric, 3), (text, 2), (log, 1)
    ]
    for proc, amount in consumers:
        for _ in range(amount):
            proc.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()