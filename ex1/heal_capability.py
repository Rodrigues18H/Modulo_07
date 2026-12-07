import abc
from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory


#HealCapability » capacidade de cura
#heal » curar
class HealCapability(abc.ABC):
    @abc.abstractmethod
    def heal(self, target: str) -> None:
        pass


#TransformCapability » Capacidade de Transformação
class TransformCapability(abc.ABC):
    def __init__(self):
        self.estado = True

    @abc.abstractmethod
    def transform(self) -> str:
        pass

    @abc.abstractmethod
    def revert(self) -> str:
        pass
