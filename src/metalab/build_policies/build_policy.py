from abc import ABC, abstractmethod

from metalab.build.primary_build import PrimaryBuild


class BuildPolicy(ABC):
    """Абстрактный интерфейс политики создания сборки агента."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Название модели стратегии."""
        raise NotImplementedError

    @abstractmethod
    def create_build(self) -> PrimaryBuild:
        """Создаёт сборку агента."""
        raise NotImplementedError
