from ex0 import Creature, CreatureFactory, FlameFactory, AquaFactory


def verify_factory(factory: CreatureFactory) -> bool:
    try:
        base: Creature = factory.create_base()
        evolved: Creature = factory.create_evolved()

        base_desc: str = base.describe()
        if (not f"{base.name} is a {base.type} type Creature" in base_desc):
            raise
        print(base_desc)
        base_attack: str = base.attack()
        if (not f"{base.name} uses" in base_attack
                and not base_attack.endswith("!")):
            raise
        print(base_attack)
        evolved_desc: str = evolved.describe()
        if (not f"{evolved.name} is a {evolved.type} type Creature"
                in evolved_desc):
            raise
        print(evolved_desc)
        evolved_attack: str = evolved.attack()
        if (not f"{evolved.name} uses" in evolved_attack
                and not evolved_attack.endswith("!")):
            raise
        print(evolved_attack)
        return True
    except Exception:
        print(" [ERROR] Factory was not valid")
        return False


def battle(crea_fact1: CreatureFactory, crea_fact2: CreatureFactory) -> None:
    crea1: Creature = crea_fact1.create_base()
    crea2: Creature = crea_fact2.create_base()
    print(crea1.describe())
    print(" vs.")
    print(crea2.describe())
    print(" fight!")
    print(crea1.attack())
    print(crea2.attack())


def main() -> None:
    flame_fact: FlameFactory = FlameFactory()
    aqua_fact: AquaFactory = AquaFactory()
    print("Testing factory")
    if (not verify_factory(flame_fact)):
        return

    print("\nTesting factory")
    if (not verify_factory(aqua_fact)):
        return

    print("\nTesting battle")
    battle(flame_fact, aqua_fact)


if __name__ == "__main__":
    main()
