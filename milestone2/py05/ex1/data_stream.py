#!/usr/bin/env python3

from abc import abstractmethod, ABC
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.validated: list[Any] = list()
        self.ingested: list[tuple[int, str]] = list()
        self.counter: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        return self.ingested.pop(0)


class NumericProcessor(DataProcessor):
    def is_objvalid(self, element: Any) -> bool:
        return isinstance(element, (int, float))

    def is_lstvalid(self, lst: Any) -> bool:
        return isinstance(lst, list) and\
            all(self.is_objvalid(element) for element in lst)

    def validate(self, data: Any) -> bool:
        if (self.is_objvalid(data) or self.is_lstvalid(data)):
            self.validated.append(data)
            return True
        return False

    def ingest(self, data: int | float | list[int] | list[float]
               | list[float | int]) -> None:
        if (data not in self.validated
                and not (self.is_objvalid(data) or self.is_lstvalid(data))):
            self.validated.append(data)
            raise Exception("Improper numeric data")
            return
        if (isinstance(data, list)):
            for element in data:
                self.ingested.append((self.counter, str(element)))
                self.counter += 1
            return
        self.ingested.append((self.counter, str(data)))
        self.counter += 1


class TextProcessor(DataProcessor):
    def is_objvalid(self, element: Any) -> bool:
        return isinstance(element, str)

    def is_lstvalid(self, lst: Any) -> bool:
        return isinstance(lst, list)\
            and all(self.is_objvalid(element) for element in lst)

    def validate(self, data: Any) -> bool:
        if (self.is_objvalid(data) or self.is_lstvalid(data)):
            self.validated.append(data)
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if (data not in self.validated
                and not (self.is_objvalid(data) or self.is_lstvalid(data))):
            raise Exception("Improper text data")
            return
        if (isinstance(data, list)):
            for element in data:
                self.ingested.append((self.counter, element))
                self.counter += 1
            return
        self.ingested.append((self.counter, data))
        self.counter += 1


class LogProcessor(DataProcessor):
    def is_objvalid(self, dct: Any) -> bool:
        return isinstance(dct, dict)\
            and len(dct.items()) == 2\
            and isinstance(list(dct.keys())[0], str)\
            and isinstance(list(dct.keys())[1], str)\
            and isinstance(list(dct.values())[0], str)\
            and isinstance(list(dct.values())[1], str)\
            and "log_level" in dct\
            and "log_message" in dct

    def is_lstvalid(self, lst: Any) -> bool:
        return isinstance(lst, list)\
            and all(self.is_objvalid(element) for element in lst)

    def validate(self, data: Any) -> bool:
        if (self.is_objvalid(data) or self.is_lstvalid(data)):
            self.validated.append(data)
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if (data not in self.validated
                and not (self.is_objvalid(data) or self.is_lstvalid(data))):
            raise Exception("Improper log data")
            return
        if (isinstance(data, list)):
            for element in data:
                values: list[str] = list(element.values())
                self.ingested.append((self.counter,
                                      str(f"{values[0]}: {values[1]}")))
                self.counter += 1
            return
        values = list(data.values())
        self.ingested.append((self.counter,
                              str(f"{values[0]}: {values[1]}")))
        self.counter += 1


class DataStream():
    def __init__(self) -> None:
        self.procs: list[DataProcessor] = list()

    def register_processing(self, proc: DataProcessor) -> None:
        self.procs.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        found: bool = False
        for element in stream:
            found = False
            for proc in self.procs:
                if (proc.validate(element)):
                    found = True
                    proc.ingest(element)
                    break
            if (not found):
                print("DataStream error - ", end="")
                print(f"Can't process element in stream: {element}")

    def print_processors_stats(self) -> None:
        if (len(self.procs) == 0):
            print("No processor found, no data")
        for proc in self.procs:
            print(f"{type(proc).__name__}: ", end="")
            print(f"total {proc.counter} items processed, ", end="")
            print(f"remaining {len(proc.ingested)} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")
    print("Initialize Data Stream...")
    datastrm: DataStream = DataStream()
    print("\n== DataStream statistics ==")
    datastrm.print_processors_stats()

    print("\nRegistering Numeric Processor")
    num_proc: NumericProcessor = NumericProcessor()

    datastrm.register_processing(num_proc)
    stream: list[Any] = ['Hello world',
                         [3.14, -1, 2.71],
                         [{'log_level': 'WARNING',
                           'log_message': 'Telnet access! Use ssh instead'},
                          {'log_level': 'INFO',
                           'log_message': 'User wil is connected'}],
                         42,
                         ['Hi', 'five']]
    print(f"\nSend first batch of data on stream: {stream}")
    datastrm.process_stream(stream)
    print("== DataStream statistics ==")
    datastrm.print_processors_stats()
    print("\nRegistering other data processors")
    text_proc: TextProcessor = TextProcessor()
    datastrm.register_processing(text_proc)
    log_proc: LogProcessor = LogProcessor()
    datastrm.register_processing(log_proc)
    print("Send the same batch again")
    datastrm.process_stream(stream)
    print("== DataStream statistics ==")
    datastrm.print_processors_stats()
    print("\nConsume some elements from the data processors: ", end="")
    print("Numeric 3, Text 2, Log 1")
    num_proc.output()
    num_proc.output()
    num_proc.output()
    text_proc.output()
    text_proc.output()
    log_proc.output()
    print("== DataStream statistics ==")
    datastrm.print_processors_stats()
