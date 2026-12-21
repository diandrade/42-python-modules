from abc import ABC, abstractmethod
from typing import Any, Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVExportPlugin:
    def _escape(self, value: str) -> str:
        if any(char in value for char in ',"\r\n'):
            return '"' + value.replace('"', '""') + '"'
        return value

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(self._escape(value) for _, value in data))


class JSONExportPlugin:
    def _escape(self, value: str) -> str:
        result = ""
        for char in value:
            if char in '"\\':
                result += "\\" + char
            elif ord(char) < 32:
                result += f"\\u{ord(char):04x}"
            else:
                result += char
        return result

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = [f'"item_{rank}": "{self._escape(value)}"'
                 for rank, value in data]
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            amount = min(nb, proc.remaining)
            data = [proc.output() for _ in range(amount)]
            if data:
                plugin.process_output(data)

    def print_processors_stats(self) -> None:
        print("\n== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data\n")
            return
        for proc in self._processors:
            print(f"{type(proc).__name__.replace('Processor', ' Processor')}: "
                  f"total {proc.total} items "
                  f"processed, remaining {proc.remaining} on processor")


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===")
    print("\nInitialize Data Stream...")
    stream = DataStream()
    first: list[Any] = [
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
    second: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    stream.print_processors_stats()

    print("Registering Processors\n")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    print(f"Send first batch of data on stream: {first}")
    stream.process_stream(first)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    stream.print_processors_stats()

    print(f"\nSend another batch of data: {second}")
    stream.process_stream(second)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
