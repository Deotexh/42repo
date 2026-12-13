from ex0.abstracts import CreatureFactory, Creature


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        from .creatures import Sproutling
        return Sproutling()

    def create_evolved(self) -> Creature:
        from .creatures import Bloomelle
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        from .creatures import Shiftling
        return Shiftling()

    def create_evolved(self) -> Creature:
        from .creatures import Morphagon
        return Morphagon()
