from collections.abc import Callable


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    get_power: Callable[[dict[str, str | int]], int] =\
            lambda x: int(x["power"])
    return sorted(artifacts,
                  key=get_power,
                  reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    cmp_power: Callable[[dict[str, str | int]], bool] =\
            lambda x: int(x["power"]) >= min_power
    return list(filter(cmp_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    get_power_list: Callable[[list[dict[str, str | int]]], list[int]] =\
        lambda dcts: [int(dct["power"]) for dct in dcts]

    power_list: list[int] = get_power_list(mages)
    get_most_powerful: Callable[[list[int]], int] =\
        lambda lst: max(lst)
    get_least_powerful: Callable[[list[int]], int] =\
        lambda lst: min(lst)
    get_average: Callable[[list[int]], float] =\
        lambda lst: round(sum(lst) / len(lst), 2)
    return {"max_power": get_most_powerful(power_list),
            "min_power": get_least_powerful(power_list),
            "avg_power": get_average(power_list)}


def main() -> None:
    arts: list[dict[str, str | int]] =\
            [{"name": "Fire Staff", "power": 92, "type": "weapon"},
             {"name": "Dead baby", "power": 0, "type": "murder evidence"},
             {"name": "Crystal Orb", "power": 85, "type": "relic"}]
    arts = artifact_sorter(arts)
    print("Testing artifact sorter...")
    for i in range(1, len(arts)):
        print(f"{arts[i - 1]["name"]} ({arts[i - 1]["power"]} power) comes",
              f"before {arts[i]["name"]} ({arts[i]["power"]} power)")

    print("\nTesting spell transformer...")
    spells: list[str] = ["fireball", "heal", "shield"]
    spells = spell_transformer(spells)
    for spell in spells:
        if (spell != spells[0]):
            print(" ", end="")
        print(spell, end="")
    print()

    mages: list = [{'name': 'Kai', 'power': 84, 'element': 'fire'},
                   {'name': 'Rowan', 'power': 57, 'element': 'water'},
                   {'name': 'Nova', 'power': 69, 'element': 'light'},
                   {'name': 'Luna', 'power': 64, 'element': 'earth'},
                   {'name': 'Riley', 'power': 81, 'element': 'water'}]
    print(f"\nMages: {mages}")
    print("Testing mage stats...")
    print(mage_stats(mages))

    print("\nTesting power filter with 75...")
    mages = power_filter(mages, 75)
    for mage in mages:
        print(f"{mage["name"]} -",
              f"{mage["element"]} mage",
              f"({mage["power"]} power)")


if __name__ == "__main__":
    main()
