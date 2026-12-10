import abc
import typing


class DataProcessor(abc.ABC):
    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        pass


class NumericProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        pass

    def ingest(self, data: int | float | list[int] | list[float] |
               list[float, int]) -> None:
        pass


class TextProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        pass

    def ingest(self, data: str | list[str]) -> None:
        pass


class LogProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        pass

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        pass
