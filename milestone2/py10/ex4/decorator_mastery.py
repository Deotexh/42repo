from functools import wraps
from collections.abc import Callable
from time import time


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time()
        res = func(*args, **kwargs)
        print(f"Spell completed in {round(time() - start, 3)} seconds")
        return res
    return inner


def power_validator(min_power: int) -> Callable:
    def power_validator(func: Callable):
        @wraps(func)
        def inner(self, spell_name: str, power: int):
            if (power >= min_power):
                return func(self, spell_name, power)
            return "Insufficient power for this spell!"
        return inner
    return power_validator


def retry_spell(max_attempts: int) -> Callable:
    def retry_spell(func: Callable):
        @wraps(func)
        def inner(*args, **kwargs):
            attempts: int = 1
            while (attempts <= max_attempts):
                try:
                    res = func(*args, **kwargs)
                except Exception:
                    if (attempts < max_attempts):
                        print("Spell failed, retrying...",
                              f"(attempt {attempts}/{max_attempts})")
                    attempts += 1
                else:
                    return res

            return f"Spell casting failed after {attempts - 1} attempts"
        return inner
    return retry_spell


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if (len(name) < 3):
            return False
        for c in name:
            if (not (c == ' ' or c.isalpha())):
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main():
    print("Testing spell timer...")

    @spell_timer
    def fireball():
        return "Fireball cast!"
    print("Casting fireball...")
    print("Result:", fireball())
    print("Function name:", fireball.__name__)

    print("\nTesting retrying spell...")

    @retry_spell(3)
    def failing_spell():
        return 42/0
    print(failing_spell())
    print("Function name:", failing_spell.__name__)

    @retry_spell(3)
    def successful_spell():
        return "Waaaaaagh spelled !"
    print(successful_spell())
    print("Function name:", successful_spell.__name__)

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Ca ca"))
    print(MageGuild.validate_mage_name("Yo1o"))
    mage = MageGuild()
    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("Federal Taxes", 2))


if __name__ == "__main__":
    main()
