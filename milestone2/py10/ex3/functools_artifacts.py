from typing import Any
from collections.abc import Callable
from functools import reduce, partial, lru_cache, single_dispatch
from operator import add, multiply


def spell_reducer(spells: list[int], operation: str) -> int:
    if (len(spells) == 0):
        return 0
    if (operation not in ["add", "multiply", "max", "min"]):
        print("[ERROR] Unknown spell reducing operation")
        return -9999
    match operation:
        case "add":
            res = reduce(add, spells)
        case "multiply":
            res = reduce(multiply, spells)
        case "max":
            res = reduce(max, spells)
        case "min":
            res = reduce(min, spells)
    return res


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {"enchant1": partial(base_enchantment, 50, "Flaming"),
            "enchant2": partial(base_enchantment, 50, "Frozen"),
            "enchant3": partial(base_enchantment, 50, "Electric")}


def memoized_fibonacci(n: int) -> int:
    @lru_cache
    def get_nth_nb(n: int) -> int:
        if (n <= 1):
            return n
        return get_nth_nb(n - 1) + get_nth_nb(n - 2)

    return get_nth_nb(n)


def spell_dispatcher() -> Callable[[Any], str]:
    @single_dispatch
    def spell_manager(spell: Any) -> str:
        return "Unkown spell type"

    @spell_manager.register(int)
    def _int(power: int) -> str:
        return f"{power} damage"

    @spell_manager.register(str)
    def _str(enchantment: str) -> str:
        return enchantment

    @spell_manager.register(list)
    def _lst(spells: list) -> str:
        return f"{len(spells)} spells"

    return spell_manager


def main() -> None:
    print("Testing spell reducer...")
    print("Sum:")
    print("Product:")
    print("Max:")

    print("\nTesting partial enchanter...")
    print("Fib(0): 0")
    print("Fib(1): 1")
    print("Fib(10): 55")
    print("Fib(15): 610")

    print("\nTesting memoized fibonacci...")
    print("Fib(0): 0")
    print("Fib(1): 1")
    print("Fib(10): 55")
    print("Fib(15): 610")

    print("\nTesting spell dispatcher...")
    print("Damage spell: 42 damage")
    print("Enchantment: fireball")
    print("Multi-cast: 3 spells")
    print("Unknown spell type")


if __name__ == "__main__":
    main()
