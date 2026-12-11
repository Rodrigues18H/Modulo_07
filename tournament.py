from ex2 import NormalStrategy, DefensiveStrategy, AggressiveStrategy, BattleStrategy
from ex1 import TransformCreatureFactory, HealingCreatureFactory
from ex0 import FlameFactory, AquaFactory, CreatureFactory


def batle(oponentes: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(oponentes)} opponents involved\n")
    print("* Battle *")


if __name__ == "__main__":
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    fabrica_cura = HealingCreatureFactory()
    fabrica_fogo = FlameFactory()
    fabrica_trans = TransformCreatureFactory()
    lista1 = [(fabrica_fogo, normal),(fabrica_cura, defensive)]
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    batle(lista1)

