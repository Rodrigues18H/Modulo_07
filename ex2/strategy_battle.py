import abc


class BattleStrategy(abc.ABC):
    @abc.abstractmethod
    def act(self) -> None:
        pass

    @abc.abstractmethod
    def is_valid(self) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self) -> None:
        pass

    def is_valid(self) -> bool:
        return True

    def attack(self) -> str:
        return "Rodrigues disse óla"


class AggressiveStrategy(BattleStrategy):
    def act(self) -> None:
        pass

    def is_valid(self) -> bool:
        return True


class DefensiveStrategy(BattleStrategy):
    def act(self) -> None:
        pass

    def is_valid(self) -> bool:
        return True
