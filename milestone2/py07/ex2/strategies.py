from abc import ABC, abstractmethod
from typing import cast
from ex0.abstracts import Creature
from ex1 import HealCapability, TransformCapability


class StrategyError(Exception):
    def __init__(self, message: str = "Unknown Strategy Error occured"):
        self.message = message
        super().__init__(self.message)


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...

    @abstractmethod
    def act(self, creature: Creature) -> None:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            raise StrategyError(f"Invalid Creature '{creature.name}' "
                                + "for this normal strategy")
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)\
            and isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            raise StrategyError(f"Invalid Creature '{creature.name}' "
                                + "for this aggressive strategy")
        print(cast(TransformCapability, creature).transform())
        print(creature.attack())
        print(cast(TransformCapability, creature).revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)\
            and isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if (not self.is_valid(creature)):
            raise StrategyError(f"Invalid Creature '{creature.name}' "
                                + "for this defensive strategy")
        print(creature.attack())
        print(cast(HealCapability, creature).heal())
