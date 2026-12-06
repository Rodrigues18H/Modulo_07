import abc
from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory


class HealCapability(abc.ABC):
    @abc.abstractmethod
    def heal(self, target: str) -> None:
        pass


class TransformCapability(abc.ABC):
    def __init__(self):
        self.estado = True
    
    @abc.abstractmethod
    def transform(self) -> str:
        pass

    @abc.abstractmethod
    def revert(self) -> str:
        pass


class Sproutling(Creature, HealCapability):
    pass


class Bloomelle(Creature, HealCapability):
    pass


class HealingCreatureFactory(CreatureFactory):
    pass
