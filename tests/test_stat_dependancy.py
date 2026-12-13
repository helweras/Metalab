from dataclasses import FrozenInstanceError

import pytest

from metalab.build.stat_dependency import StatDependency
from metalab.build.stats import PrimaryStat, SecondaryStat


class TestStatDependency:
    """Тесты зависимости характеристик."""

    def test_init(self):
        """Проверяет инициализацию."""
        dependency = StatDependency(
            PrimaryStat.STRENGTH,
            SecondaryStat.HEALTH,
            2,
        )

        assert dependency.source == PrimaryStat.STRENGTH
        assert dependency.target == SecondaryStat.HEALTH
        assert dependency.coefficient == 2
        assert dependency.multiplier == 1

    def test_init_with_multiplier(self):
        """Проверяет инициализацию с множителем."""
        dependency = StatDependency(
            PrimaryStat.STRENGTH,
            SecondaryStat.HEALTH,
            2,
            3,
        )

        assert dependency.multiplier == 3

    @pytest.mark.parametrize(
        "source, target",
        [
            ("STRENGTH", SecondaryStat.HEALTH),
            (PrimaryStat.STRENGTH, "HEALTH"),
        ],
    )
    def test_init_invalid_stats(self, source, target):
        """Проверяет недопустимые типы характеристик."""
        with pytest.raises(TypeError):
            StatDependency(source, target, 1)

    @pytest.mark.parametrize(
        "coefficient, multiplier",
        [
            ("2", 1),
            (2.5, 1),
            (True, 1),
            (2, "3"),
            (2, 3.5),
            (2, False),
        ],
    )
    def test_init_invalid_types(self, coefficient, multiplier):
        """Проверяет недопустимые типы числовых полей."""
        with pytest.raises(TypeError):
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                coefficient,
                multiplier,
            )

    @pytest.mark.parametrize(
        "coefficient, multiplier",
        [
            (0, 1),
            (-1, 1),
            (1, 0),
            (1, -1),
        ],
    )
    def test_init_non_positive_values(self, coefficient, multiplier):
        """Проверяет запрет неположительных значений."""
        with pytest.raises(ValueError):
            StatDependency(
                PrimaryStat.STRENGTH,
                SecondaryStat.HEALTH,
                coefficient,
                multiplier,
            )

    def test_immutable(self):
        """Проверяет неизменяемость объекта."""
        dependency = StatDependency(
            PrimaryStat.STRENGTH,
            SecondaryStat.HEALTH,
            2,
        )

        with pytest.raises(FrozenInstanceError):
            dependency.coefficient = 5
