from ex0 import FlameFactory, AquaFactory, CreatureFactory


def verify_obeject(criatura: CreatureFactory | CreatureFactory) -> None:
    criatura_base = criatura.create_base()
    criatura_evoluida = criatura.create_evolved()
    print(criatura_base.describe())
    print(criatura_base.attack())

    print(criatura_evoluida.describe())
    print(criatura_evoluida.attack())


def fight(flaq: CreatureFactory, aqua: CreatureFactory) -> None:
    flaq_base = flaq.create_base()
    aqua_base = aqua.create_base()
    print(flaq_base.describe())
    print(" vs.")
    print(aqua_base.describe())
    print(" fight!")
    print(flaq_base.attack())
    print(aqua_base.attack())


if __name__ == "__main__":
    print("Testing factory")
    Flam = FlameFactory()
    verify_obeject(Flam)

    print("\nTesting factory")
    Aqua = AquaFactory()
    verify_obeject(Aqua)

    print("\nTesting battle")
    fight(Flam, Aqua)
