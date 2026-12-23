from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    return lambda target, power: (spell1(target, power),
                                  spell2(target, power))


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    return lambda target, power: base_spell(target, power * multiplier)


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    return lambda target, power: spell(target, power)\
            if condition(target, power) else "Spell fizzled"


def spell_sequence(spells: list[Callable]) -> Callable:
    return lambda target, power: [spell(target, power) for spell in spells]


def main() -> None:
    fireball: Callable = lambda t, p: f"Fireball hits {t} for {p} HP"
    heal: Callable = lambda t, p: f"Heals {t} for {p} HP"
    print("Testing spell combiner...")
    tmp = spell_combiner(fireball, heal)
    print("Combined spell result:", tmp("Dragon", 10))

    print("\nTesting power amplifier...")
    tmp = power_amplifier(fireball, 3)
    print("Expected: Original=10, Amplified=30")
    print(" Original:", fireball("Baby", 10))
    print(" Amplified:", tmp("Baby", 10))

    print("\nTesting testing conditional caster...")
    print("Spell will fizzle if power is odd")
    tmp = conditional_caster(lambda t, p: p % 2 == 0, fireball)
    print("With power 3:", tmp("Mom", 3))
    print("With power 16:", tmp("Mom", 16))


if __name__ == "__main__":
    main()
