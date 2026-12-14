from abc import ABC, abstractmethod
from typing import Any

Numeric = int | float | list[int | float]


class ValidationError(Exception):
    def __init__(self, message: str = "Unknown validation error") -> None:
        super().__init__(message)


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass


class NumericProcessor(DataProcessor):
    ingested_numbers: list[tuple] = []
    validated_numbers: list[Numeric] = []

    def validate(self, data: Any) -> bool:
        try:
            if type(data) is str:
                float(data)
            self.validated_numbers.append(data)
            return True
        except ValueError:
            return False

    def ingest(self, data: Any) -> None:
        items: list

        try:
            for number in self.validated_numbers:
                if data == number:
                    items = data if isinstance(data, list) else [data]
                    for item in items:
                        self.ingested_numbers.append((self.rank, str(item)))
                        self.rank += 1
                    print(f" Processing data: {data}")
                    return
            raise ValidationError("Improper numeric data")
        except ValidationError as e:
            print(f" Got exception: {e}")

    def output(self) -> tuple[int, str]:
        if not self.ingested_numbers:
            raise IndexError("No data to output")
        return self.ingested_numbers.pop(0)


class TextProcessor(DataProcessor):
    ingested_texts: list[tuple] = []
    validated_texts: list[str | list[str]] = []

    def validate(self, data: Any) -> bool:
        is_text = type(data) is str
        is_text_list = (
            type(data) is list
            and all(type(item) is str for item in data)
        )
        if is_text or is_text_list:
            self.validated_texts.append(data)
            return True
        return False

    def ingest(self, data: Any) -> None:
        items: list

        try:
            for text in self.validated_texts:
                if data == text:
                    items = data if isinstance(data, list) else [data]
                    for item in items:
                        self.ingested_texts.append((self.rank, item))
                        self.rank += 1
                    print(f" Processing data: {data}")
                    return
            raise ValidationError("Improper text data")
        except ValidationError as e:
            print(f" Got exception: {e}")

    def output(self) -> tuple[int, str]:
        if not self.ingested_texts:
            raise IndexError("No data to output")
        return self.ingested_texts.pop(0)


class LogProcessor(DataProcessor):
    pass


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
    textProcessor.ingest(data)
    print(" Extracting 1 value...")
    for _ in range(1):
        rank, value = textProcessor.output()
        print(f" Text value {rank}: {value}")
    print()


def main() -> None:
    numericProcessor: NumericProcessor = NumericProcessor()
    textProcessor: TextProcessor = TextProcessor()

    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    display_numeric_processor(numericProcessor)
    display_text_processor(textProcessor)


if __name__ == "__main__":
    main()
