
from typing import Iterable

from metalab.build.primary_build import PrimaryBuild
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stat_dependency import StatDependency
from metalab.build.stats import SecondaryStat


class BuildCalculator:
    """Рассчитывает вторичные характеристики на основе первичных."""

    def __init__(self, dependencies: Iterable[StatDependency]):
        """
        Инициализирует калькулятор.

        Args:
            dependencies: Набор зависимостей между характеристиками.
        """
        self._dependencies = tuple(dependencies)

    def calculate(self, primary_build: PrimaryBuild) -> SecondaryBuild:
        """
        Рассчитывает вторичные характеристики.

        Значения характеристик, зависящих от нескольких первичных,
        суммируются.

        Args:
            primary_build: Билд с первичными характеристиками.

        Returns:
            Билд с рассчитанными вторичными характеристиками.
        """
        # Изначально все вторичные характеристики равны нулю.
        secondary_stats = {stat: 0 for stat in SecondaryStat}

        # Рассчитываем каждую зависимость и суммируем результаты.
        for dependency in self._dependencies:
            source_value = primary_build.stats.get(dependency.source, 0)

            secondary_stats[dependency.target] += (
                source_value
                * dependency.coefficient
                * dependency.multiplier
            )

        return SecondaryBuild(stats=secondary_stats)
