from abc import ABC, abstractmethod
from typing import Any

Numeric = int | float | list[int | float]


class ValidationError(Exception):
    def __init__(self, message: str = "Unknown validation error") -> None:
        super().__init__(message)


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._rank: int = 0

    @property
    def rank(self) -> int:
        return self._rank

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    @abstractmethod
    def output(self) -> tuple[int, str]:
        pass


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._ingested_numbers: list[tuple[int, str]] = []
        self._validated_numbers: list[Numeric] = []

    def validate(self, data: Any) -> bool:
        try:
            if type(data) is str:
                float(data)
            self._validated_numbers.append(data)
            return True
        except ValueError:
            return False

    def ingest(self, data: Any) -> None:
        items: list

        try:
            for number in self._validated_numbers:
                if data == number:
                    items = data if isinstance(data, list) else [data]
                    for item in items:
                        self._ingested_numbers.append((self._rank, str(item)))
                        self._rank += 1
                    print(f" Processing data: {data}")
                    return
            raise ValidationError("Improper numeric data")
        except ValidationError as e:
            print(f" Got exception: {e}")

    def output(self) -> tuple[int, str]:
        if not self._ingested_numbers:
            raise IndexError("No data to output")
        return self._ingested_numbers.pop(0)


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._ingested_texts: list[tuple[int, str]] = []
        self._validated_texts: list[str | list[str]] = []

    def validate(self, data: Any) -> bool:
        is_text = type(data) is str
        is_text_list = (
            type(data) is list
            and all(type(item) is str for item in data)
        )
        if is_text or is_text_list:
            self._validated_texts.append(data)
            return True
        return False

    def ingest(self, data: Any) -> None:
        items: list

        try:
            for text in self._validated_texts:
                if data == text:
                    items = data if isinstance(data, list) else [data]
                    for item in items:
                        self._ingested_texts.append((self._rank, item))
                        self._rank += 1
                    print(f" Processing data: {data}")
                    return
            raise ValidationError("Improper text data")
        except ValidationError as e:
            print(f" Got exception: {e}")

    def output(self) -> tuple[int, str]:
        if not self._ingested_texts:
            raise IndexError("No data to output")
        return self._ingested_texts.pop(0)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._ingested_logs: list[tuple[int, dict[str, str]]] = []
        self._validated_logs: list[dict | list[dict]] = []

    def validate(self, data: Any) -> bool:
        is_log = type(data) is dict
        is_log_list = (
            type(data) is list
            and all(type(item) is dict for item in data)
        )
        if is_log or is_log_list:
            self._validated_logs.append(data)
            return True
        return False

    def ingest(self, data: Any) -> None:
        items: list

        try:
            for log in self._validated_logs:
                if data == log:
                    items = data if isinstance(data, list) else [data]
                    for item in items:
                        self._ingested_logs.append((self._rank, item))
                        self._rank += 1
                    print(f" Processing data: {data}")
                    return
            raise ValidationError("Improper log data")
        except ValidationError as e:
            print(f" Got exception: {e}")

    def output(self) -> tuple[int, str]:
        if not self._ingested_logs:
            raise IndexError("No data to output")
        rank, entry = self._ingested_logs.pop(0)
        return rank, f"{entry['log_level']}: {entry['log_message']}"


def display_numeric_processor(numericProcessor: NumericProcessor) -> None:
    data = [1, 2, 3, 4, 5]

    print(f" Trying to validate input '42': "
          f"{numericProcessor.validate('42')}")
    print(f" Trying to validate input 'Hello': "
          f"{numericProcessor.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numericProcessor.ingest('foo')
    except ValidationError as e:
        print(f" Got exception: {e}")
    print(f" Processing data: {data}")
    numericProcessor.validate(data)
    numericProcessor.ingest(data)
    print(" Extracting 3 values...")
    for _ in range(3):
        rank, value = numericProcessor.output()
        print(f" Numeric value {rank}: {value}")
    print()


def display_text_processor(textProcessor: TextProcessor) -> None:
    data = ['Hello', 'Nexus', 'World']

    print(f" Trying to validate input '42': "
          f"{textProcessor.validate(42)}")
    print(f" Processing data: {data}")
    textProcessor.validate(data)
    textProcessor.ingest(data)
    print(" Extracting 1 value...")
    for _ in range(1):
        rank, value = textProcessor.output()
        print(f" Text value {rank}: {value}")
    print()


def display_log_processor(logProcessor: LogProcessor) -> None:
    data: list[dict] = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server",
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!",
        },
    ]

    print(f" Trying to validate input 'Hello': "
          f"{logProcessor.validate('Hello')}")
    print(f" Processing data: {data}")
    logProcessor.validate(data)
    logProcessor.ingest(data)
    print("Extracting 2 values...")
    for _ in range(2):
        rank, value = logProcessor.output()
        print(f" Log entry {rank}: {value}")
    print()


def main() -> None:
    numericProcessor: NumericProcessor = NumericProcessor()
    textProcessor: TextProcessor = TextProcessor()
    logProcessor: LogProcessor = LogProcessor()

    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    display_numeric_processor(numericProcessor)
    print("Testing Text Processor...")
    display_text_processor(textProcessor)
    print("Testing Log Processor...")
    display_log_processor(logProcessor)


if __name__ == "__main__":
    main()
