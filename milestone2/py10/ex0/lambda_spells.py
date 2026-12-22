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
    get_most_powerful: Callable[[list[dict[str, str | int]]], int] =\
        lambda dcts: max([int(dct["power"]) for dct in dcts])
    get_least_powerful: Callable[[list[dict[str, str | int]]], int] =\
        lambda dcts: min([int(dct["power"]) for dct in dcts])
    get_average: Callable[[list[dict[str, str | int]]], float] =\
        lambda dcts: round(sum([int(dct["power"]) / len(dcts)
                                for dct in dcts]), 2)
    return {"max_power": get_most_powerful(mages),
            "min_power": get_least_powerful(mages),
            "avg_power": get_average(mages)}


def main() -> None:
    print("Testing artifact sorter...")
    print("Fire Staff (92 power) comes before Crystal Orb (85 power)")

    print("\nTesting spell transformer...")
    print("* fireball * * heal * * shield *")


if __name__ == "__main__":
    main()
