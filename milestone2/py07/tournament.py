from ex0.abstracts import Creature, CreatureFactory
from ex0.creature_factories import AquaFactory, FlameFactory
from ex1.creature_factories import (HealingCreatureFactory,
                                    TransformCreatureFactory)
from ex2.strategies import (BattleStrategy, NormalStrategy, DefensiveStrategy,
                            AggressiveStrategy, StrategyError)


def battle(contenders: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(contenders)} opponents involved")
    fighters: list[tuple[Creature, BattleStrategy]] = list()
    for contender in contenders:
        fighters.append((contender[0].create_base(), contender[1]))
    for i in range(0, len(fighters)):
        for j in range(i + 1, len(fighters)):
            print("\n * Battle *")
            print(fighters[i][0].describe())
            print(" vs.")
            print(fighters[j][0].describe())
            print(" now fight!")
            try:
                fighters[i][1].act(fighters[i][0])
                fighters[j][1].act(fighters[j][0])
            except StrategyError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


def main() -> None:
    aqua_fact: AquaFactory = AquaFactory()
    flame_fact: FlameFactory = FlameFactory()
    healing_fact: HealingCreatureFactory = HealingCreatureFactory()
    transform_fact: TransformCreatureFactory = TransformCreatureFactory()

    nstrat: NormalStrategy = NormalStrategy()
    astrat: AggressiveStrategy = AggressiveStrategy()
    dstrat: DefensiveStrategy = DefensiveStrategy()

    print("Tournament 0 (basic)")
    contenders: list[tuple[CreatureFactory, BattleStrategy]] =\
        [
         (flame_fact, nstrat),
         (healing_fact, dstrat)
         ]
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle(contenders)

    print("\nTournament 1 (error)")
    contenders = [
        (flame_fact, astrat),
        (healing_fact, dstrat)
    ]
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(contenders)

    print("\nTournament 2 (multiple)")
    contenders = [
        (aqua_fact, nstrat),
        (healing_fact, dstrat),
        (transform_fact, astrat)
    ]
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle(contenders)


if __name__ == "__main__":
    main()
