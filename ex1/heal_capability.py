import abc


# HealCapability » capacidade de cura
# heal » curar
class HealCapability(abc.ABC):
    @abc.abstractmethod
    def heal(self) -> str:
        pass


# TransformCapability » Capacidade de Transformação
class TransformCapability(abc.ABC):
    def __init__(self) -> None:
        self.estado = 0

    @abc.abstractmethod
    def transform(self) -> str:
        pass

    @abc.abstractmethod
    def revert(self) -> str:
        pass
