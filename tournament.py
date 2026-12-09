from ex2 import NormalStrategy, DefensiveStrategy, AggressiveStrategy, BattleStrategy
from ex1 import TransformCreatureFactory, HealingCreatureFactory
from ex0 import FlameFactory, AquaFactory, CreatureFactory


def time_to_fight(lutador1: CreatureFactory, lutador2: CreatureFactory) -> None:
    print(lutador1.describe())
    print(" vs")
    print(lutador2.describe())

def figth(oponentes: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(oponentes)} opponents involved\n")

    print("* Battle *")
    if (len(oponentes) == 2):
        time_to_fight(oponentes[0], oponentes[1])


if __name__ == "__main__":
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    fabrica_cura = HealingCreatureFactory()
    fabrica_fogo = FlameFactory()
    fabrica_trans = TransformCreatureFactory()
    trans1 = fabrica_trans.create_evolved()
    fogo1 = fabrica_fogo.create_base()
    cura1 = fabrica_cura.create_base()
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    oponentes = [(fogo1, normal), (cura1, defensive)]
    #print(oponentes)
    #figth(oponentes)
    aggressive.act(trans1)
