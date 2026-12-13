import pytest

from metalab.build.build_calculator import BuildCalculator
from metalab.build.primary_build import PrimaryBuild
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stat_dependency import StatDependency
from metalab.build.stats import PrimaryStat, SecondaryStat


class TestBuildCalculator:
    """Тесты калькулятора характеристик."""

    def test_init(self):
        """Проверяет инициализацию."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                1,
            )
        ]

        calculator = BuildCalculator(dependencies)

        assert calculator._dependencies == tuple(dependencies)

    def test_init_converts_dependencies_to_tuple(self):
        """Проверяет преобразование зависимостей в кортеж."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                1,
            )
        ]

        calculator = BuildCalculator(dependencies)

        dependencies.clear()

        assert len(calculator._dependencies) == 1

    def test_calculate(self):
        """Проверяет расчёт вторичных характеристик."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                1,
            )
        ]

        calculator = BuildCalculator(dependencies)
        primary_build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 5}
        )

        result = calculator.calculate(primary_build)

        assert isinstance(result, SecondaryBuild)
        assert result.stats[SecondaryStat.HEALTH] == 10

    def test_calculate_sums_dependencies(self):
        """Проверяет суммирование зависимостей."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                1,
            ),
            StatDependency(
                PrimaryStat.AGILITY,
                SecondaryStat.HEALTH,
                3,
                1,
            ),
        ]

        calculator = BuildCalculator(dependencies)
        primary_build = PrimaryBuild(
            stats={
                PrimaryStat.STRENGTH: 5,
                PrimaryStat.AGILITY: 4,
            }
        )

        result = calculator.calculate(primary_build)

        assert result.stats[SecondaryStat.HEALTH] == 22

    def test_calculate_uses_coefficient_and_multiplier(self):
        """Проверяет применение коэффициента и множителя."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                3,
            )
        ]

        calculator = BuildCalculator(dependencies)
        primary_build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 5}
        )

        result = calculator.calculate(primary_build)

        assert result.stats[SecondaryStat.HEALTH] == 30

    def test_calculate_missing_primary_stat(self):
        """Проверяет отсутствие первичной характеристики."""
        dependencies = [
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                2,
                1,
            )
        ]

        calculator = BuildCalculator(dependencies)
        primary_build = PrimaryBuild(stats={})

        result = calculator.calculate(primary_build)

        assert result.stats[SecondaryStat.HEALTH] == 0

    def test_calculate_without_dependencies(self):
        """Проверяет расчёт без зависимостей."""
        calculator = BuildCalculator([])
        primary_build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 10}
        )

        result = calculator.calculate(primary_build)

        assert all(value == 0 for value in result.stats.values())