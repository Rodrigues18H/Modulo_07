import abc
from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory
from .heal_capability import TransformCapability


class Shiftling(Creature, TransformCapability):
    def __init__(self, nome, type_creature) -> None:
        super().__init__(nome, type_creature)

    def revert(self) -> str:
        return f"{self.nome} returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self, nome, type_creature) -> None:
        super().__init__(nome, type_creature)

    def revert(self) -> str:
        return f"{self.nome} returns to normal."


#Fábrica de Transformação de Criaturas
class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Shiftling("Shiftling", " Normal")

    def create_evolved(self) -> Creature:
        return Morphagon("Morphagon", "Normal/Dragon")
