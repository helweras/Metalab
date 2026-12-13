from abc import ABC, abstractmethod

from metalab.build.primary_build import PrimaryBuild


class BuildPolicy(ABC):
    """Абстрактный интерфейс политики создания сборки агента."""

    @abstractmethod
    def create_build(self) -> PrimaryBuild:
        """Создаёт сборку агента."""
        raise NotImplementedError
