from ex2 import (NormalStrategy, DefensiveStrategy, AggressiveStrategy,
                 BattleStrategy, NotSuported)
from ex1 import TransformCreatureFactory, HealingCreatureFactory
from ex0 import FlameFactory, AquaFactory, CreatureFactory


def batle(oponentes: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(oponentes)} opponents involved")
    for i in range(len(oponentes)):
        for j in range(i + 1, (len(oponentes))):
            print("\n* Battle *")
            fabrica_1, estrategy_1 = oponentes[i]
            fabrica_2, estrategy_2 = oponentes[j]
            criatura_1 = fabrica_1.create_base()
            criatura_2 = fabrica_2.create_base()
            print(criatura_1.describe())
            print(" vs")
            print(criatura_2.describe())
            print(" now fight!")
            try:
                estrategy_1.act(criatura_1)
                estrategy_2.act(criatura_2)
            except NotSuported as erro:
                print(erro)
                break


if __name__ == "__main__":
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    fabrica_cura = HealingCreatureFactory()
    fabrica_fogo = FlameFactory()
    fabrica_agua = AquaFactory()
    fabrica_trans = TransformCreatureFactory()
    oponentes = [(fabrica_fogo, normal), (fabrica_cura, defensive)]
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    batle(oponentes)

    print("\nTournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    oponentes = [(fabrica_fogo, aggressive), (fabrica_cura, defensive)]
    batle(oponentes)

    print("\nTournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    oponentes = [(fabrica_agua, normal), (fabrica_cura, defensive),
                 (fabrica_trans, aggressive)]
    batle(oponentes)
