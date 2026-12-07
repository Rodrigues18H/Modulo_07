from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory
from .heal_capability import TransformCapability


class Shiftling(Creature, TransformCapability):
    def __init__(self, nome: str, type_creature: str) -> None:
        Creature.__init__(self, nome, type_creature)
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.estado = 1
        return f"{self.nome} shifts into a sharper form!"

    def revert(self) -> str:
        self.estado = 0
        return f"{self.nome} returns to normal."

    def attack(self) -> str:
        if self.estado == 0:
            self.estado = 1
            return f"{self.nome} attacks normally."
        return f"{self.nome} performs a boosted strike!"


class Morphagon(Creature, TransformCapability):
    def __init__(self, nome: str, type_creature: str) -> None:
        Creature.__init__(self, nome, type_creature)
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.estado = 1
        return f"{self.nome} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.estado = 0
        return f"{self.nome} stabilizes its form."

    def attack(self) -> str:
        if self.estado == 0:
            self.estado = 1
            return f"{self.nome} attacks normally."
        return f"{self.nome} unleashes a devastating morph strike!"


# Fábrica de Transformação de Criaturas
class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Shiftling:
        return Shiftling("Shiftling", " Normal")

    def create_evolved(self) -> Morphagon:
        return Morphagon("Morphagon", "Normal/Dragon")
