#!/usr/bin/env python3

from abc import abstractmethod, ABC
from typing import Any


class DataProcessor(ABC):
    def __init__(self):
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
    def is_objvalid(self, element: Any):
        return isinstance(element, (int, float))

    def is_lstvalid(self, lst: Any):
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
    def is_objvalid(self, element: Any):
        return isinstance(element, str)

    def is_lstvalid(self, lst: Any):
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
    def is_objvalid(self, dct: Any):
        return isinstance(dct, dict)\
            and len(dct.items()) == 2\
            and isinstance(list(dct.keys())[0], str)\
            and isinstance(list(dct.keys())[1], str)\
            and isinstance(list(dct.values())[0], str)\
            and isinstance(list(dct.values())[1], str)\
            and "log_level" in dct\
            and "log_message" in dct

    def is_lstvalid(self, lst: Any):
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
                self.ingested.append((self.counter, element))
                self.counter += 1
            return
        self.ingested.append((self.counter, data))
        self.counter += 1


class DataStream():
    def __init__(self):
        self.procs: list[DataProcessor] = list()

    def register_processing(self, proc: DataProcessor) -> None:
        self.procs.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            for proc in self.procs:
                if (proc.validate(stream)):
                    proc.ingest(stream)
                    break
            print(f"DataStream error - \
            Can't process element in stream: {element}")

    def print_processors_stats(self) -> None:
        for proc in self.procs:
            print(f"{proc}: total {proc.counter} items processed,\
            remaining {len(proc.ingested)} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")
    print("Testing Numeric Processor...")
    numProc: NumericProcessor = NumericProcessor()
    print(f"Trying to validate input '42': {numProc.validate(42)}")
    print(f"Trying to validate input 'Hello': {numProc.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numProc.ingest('foo')
    except Exception as e:
        print(f"Got exception: {e}")
    numData: list[int] = [1, 2, 3, 4, 5]
    print(f"Processing data: {numData}")
    numProc.validate(numData)
    numProc.ingest(numData)
    print("Extracting 3 values...")
    for _ in range(0, 3):
        out: Any = numProc.output()
        print(f"Numeric value {out[0]}: {out[1]}")

    print("\nTesting Text Processor...")
    textProc: TextProcessor = TextProcessor()
    print(f"Trying to validate input '42': {textProc.validate(42)}")
    textData: list[str] = ['Hello', 'Nexus', 'World']
    print(f"Processing data: {textData}")
    for text in textData:
        textProc.validate(text)
        textProc.ingest(text)
    print("Extracting 1 value...")
    textOut: Any = textProc.output()
    print(f"Text value {textOut[0]}: {textOut[1]}")

    print("\nTesting Log Processor...")
    logProc: LogProcessor = LogProcessor()
    print(f"Trying to validate input 'Hello': {logProc.validate("Hello")}")
    print("Trying to validate input a bad dict: ", end="")
    print(f"{logProc.validate({"laga": "This is an emergency."})}")
    logData: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR ', 'log_message': 'Unauthorized access!!'}
    ]
    print(f"Processing data: {logData}")
    for log in logData:
        logProc.validate(log)
        logProc.ingest(log)
    print("Extracting 2 values...")
    for _ in range(0, 2):
        out = logProc.output()
        print(f"Log entry {out[0]}: {out[1]}")
