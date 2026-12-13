
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from metalab.build.stats import PrimaryStat


@dataclass(frozen=True)
class PrimaryBuild:
    """Билд первичных характеристик."""

    stats: Mapping[PrimaryStat, int]

    def __post_init__(self) -> None:
        """Проверяет и защищает характеристики."""
        stats = dict(self.stats)

        for stat, value in stats.items():
            if not isinstance(stat, PrimaryStat):
                raise TypeError("Ключ должен быть PrimaryStat")

            if not isinstance(value, int) or isinstance(value, bool):
                raise TypeError("Значение должно быть целым числом")

            if value < 0:
                raise ValueError("Значение не может быть отрицательным")

        object.__setattr__(
            self,
            "stats",
            MappingProxyType(stats)
        )
