from ex0 import Creature, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory

def main() -> None:
    healing_fact: HealingCreatureFactory = HealingCreatureFactory()
    print("Testing Creature with healing capability")
    heal_base: Creature = healing_fact.create_base()
    heal_evolved: Creature = healing_fact.create_evolved()

    print(" base:")
    print(heal_base.describe())
    print(heal_base.attack())
    print(heal_base.heal())
    print(" evolved:")
    print(heal_evolved.describe())
    print(heal_evolved.attack())
    print(heal_evolved.heal())

    transforming_fact: TransformingCreatureFactory = TransformCreatureFactory()
    print("\nTesting Creature with transforming capability")
    transform_base: Creature = transforming_fact.create_base()
    transform_evolved: Creature = transforming_fact.create_evolved()

    print(" base:")
    print(transform_base.describe())
    print(transform_base.attack())
    print(transform_base.transform())
    print(transform_base.attack())
    print(transform_base.revert())
    print(" evolved:")
    print(transform_evolved.describe())
    print(transform_evolved.attack())
    print(transform_evolved.transform())
    print(transform_evolved.attack())
    print(transform_evolved.revert())


if __name__ == "__main__":
    main()
