from ex2 import NormalStrategy, DefensiveStrategy, AggressiveStrategy
from ex1 import TransformCreatureFactory, HealingCreatureFactory
from ex0 import FlameFactory, AquaFactory, CreatureFactory


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    fabrica_cura = HealingCreatureFactory()
    fabrica_fogo = FlameFactory()
    fogo1 = fabrica_fogo.create_base()
    cura1 = fabrica_cura.create_base()

    normal_estartegy = NormalStrategy()
    defensive_strategy = DefensiveStrategy()
    aggressive_strategy = AggressiveStrategy()
