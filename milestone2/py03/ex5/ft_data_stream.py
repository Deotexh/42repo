#!/usr/bin/env python3

import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players: list[str] = ["Laurent", "Gaspard", "Ugo", "Behzad", "Jessie",
                          "Victor", "Kim", "Quentin", "Arnaud", "Valentin",
                          "Kevin", "Noa", "Bastien", "Tom", "Enzo",
                          "Theophile"]
    actions: list[str] = ["jump", "eat", "sleep", "punch", "die", "win",
                          "lose", "explode", "bully", "cry", "pray",
                          "evaluate", "end it all", "find the flag",
                          "search paternal figure", "wait for food delivery",
                          "ragebait on X", "get on a national operation",
                          "dance", "teabag", "go b", "rush b", "plant spike"]
    while (42):
        yield (players[random.randint(0, len(players) - 1)],
               actions[random.randint(0, len(actions) - 1)])


def consume_event(events: list[tuple[str, str]]) -> \
        typing.Generator[tuple[str, str], None, None]:
    while (len(events) > 0):
        yield events.pop(random.randint(0, len(events) - 1))


if __name__ == "__main__":
    event_gen: typing.Generator[tuple[str, str], None, None] = gen_event()
    print(" Game Data Steam Processor ".center(33, "="))
    i: int = 0
    while (i < 1000):
        tmp: tuple[str, str] = next(event_gen)
        print(f"Event {i}: Player {tmp[0]} did action {tmp[1]}")
        i += 1
    ten_events: list[tuple[str, str]] = list()
    i = 0
    while (i < 10):
        ten_events.append(next(event_gen))
        i += 1
    print(f"Built list of 10 events: {ten_events}")
    consumer: typing.Generator[tuple[str, str], None, None]\
        = consume_event(ten_events)
    for event in consumer:
        print(f"Got event from list: {event}")
        print(f"Remains in list: {ten_events}")
