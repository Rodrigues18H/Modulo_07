from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory
from .heal_capability import HealCapability


class Sproutling(Creature, HealCapability):
    def __init__(self, nome: str, type_creature: str) -> None:
        super().__init__(nome, type_creature)

    def attack(self) -> str:
        return f"{self.nome} uses Vine Whip!"

    def heal(self) -> str:
        return f"{self.nome} heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self, nome: str, type_creature: str) -> None:
        super().__init__(nome, type_creature)

    def attack(self) -> str:
        return f"{self.nome} uses Petal Dance!"

    def heal(self) -> str:
        return f"{self.nome} heals itself and others for a large amount"


# fabrica de criaturas de cura
class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling("Sproutling", "Grass")

    def create_evolved(self) -> Bloomelle:
        return Bloomelle("Bloomelle", " Grass/Fairy")
