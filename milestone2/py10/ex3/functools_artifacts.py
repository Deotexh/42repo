from typing import Any
from collections.abc import Callable
from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul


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
            res = reduce(mul, spells)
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
    @singledispatch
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
    spells = [42, 41, 59, 2]
    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spells, "add")}")
    print(f"Product: {spell_reducer(spells, "multiply")}")
    print(f"Max: {spell_reducer(spells, "max")}")
    print(f"Min: {spell_reducer(spells, "min")}")
    print("Invalid:")
    print(spell_reducer(spells, "kaka"))

    print("\nTesting partial enchanter...")
    enchanter: Callable = lambda p, e, t: f"{e} {t} ({p} power)"
    partial_enchants = partial_enchanter(enchanter)
    print(f"Partial enchant 1: {partial_enchants["enchant1"]("Orb")}")
    print(f"Partial enchant 2: {partial_enchants["enchant2"]("Orb")}")
    print(f"Partial enchant 3: {partial_enchants["enchant3"]("Orb")}")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    spell_manager = spell_dispatcher()
    print(f"Damage spell: {spell_manager(42)}")
    print(f"Enchantment: {spell_manager("fireball")}")
    print(f"Multi-cast: {spell_manager([1, 2, 8])}")
    print(f"Unknown spell type: {spell_manager({})}")


if __name__ == "__main__":
    main()
