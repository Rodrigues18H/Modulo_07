import abc
from ex0.creature import Creature
from ex0.creature_Factory import CreatureFactory
from .heal_capability import HealCapability


class Sproutling(Creature, HealCapability):
    pass


class Bloomelle(Creature, HealCapability):
    pass


#fabrica de criaturas de cura
class HealingCreatureFactory(CreatureFactory):
    pass
