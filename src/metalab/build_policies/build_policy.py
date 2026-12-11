from abc import ABC, abstractmethod

from metalab.build import Build


class BuildPolicy(ABC):
    """Абстрактный интерфейс политики создания сборки агента."""

    @abstractmethod
    def create_build(self) -> Build:
        """Создаёт сборку агента."""
        raise NotImplementedError