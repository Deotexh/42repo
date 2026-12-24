from collections.abc import Callable


def mage_counter() -> Callable:
    count = 0

    def incrementer():
        nonlocal count
        count += 1
        return count
    return incrementer


def spell_accumulator(initial_power: int) -> Callable:
    total = initial_power

    def incrementer(add: int) -> int:
        nonlocal total
        total += add
        return total
    return incrementer


def enchantment_factory(enchantment_type: str) -> Callable:
    return lambda wp: f"{enchantment_type} {wp}"


def memory_vault() -> dict[str, Callable]:
    vault: dict = dict()

    def store(key, value) -> None:
        vault.update({key: value})

    def recall(key):
        if (key in vault):
            return vault[key]
        return "Memory not found"
    return {"store": store, "recall": recall}


def main() -> None:
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print("counter_a call 1:", counter_a())
    print("counter_a call 2:", counter_a())
    print("counter_b call 1:", counter_b())

    print("\nTesting spell accumulator...")
    accum = spell_accumulator(100)
    print("Base 100, add 20:", accum(20))
    print("Base 100, add 30:", accum(30))

    print("\nTesting enchantment factory...")
    fire_aspect = enchantment_factory("Flaming")
    print(fire_aspect("Sword"))
    frost_walker = enchantment_factory("Frozen")
    print(frost_walker("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    print("Creating first vault...")
    print("Store 'secret' = 42")
    vault["store"]("secret", 42)
    print("Recall 'secret':", vault["recall"]("secret"))
    print("Recall 'unknown':", vault["recall"]("unknown"))
    print("Creating second vault...")
    vault2 = memory_vault()
    print("Recall 'secret':", vault2["recall"]("secret"))


if __name__ == "__main__":
    main()
