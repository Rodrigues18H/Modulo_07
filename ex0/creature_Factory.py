import abc
import typing
from .creature import Aquabub, Pyrodon, Flameling, Torragon, Creature


class CreatureFactory(abc.ABC):
    @abc.abstractmethod
    def create_base(self) -> typing.Any:
        pass

    @abc.abstractmethod
    def create_evolved(self) -> typing.Any:
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Flameling("Flameling", "Fire")

    def create_evolved(self) -> Creature:
        return Pyrodon("Pyrodon", "Fire/Flying")


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Aquabub("Aquabub", "Water")

    def create_evolved(self) -> Creature:
        return Torragon("Torragon", "Water")
