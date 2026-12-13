from dataclasses import FrozenInstanceError

import pytest

from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat


class TestSecondaryBuild:
    """Тесты билда вторичных характеристик."""

    def test_init(self):
        """Проверяет инициализацию."""
        build = SecondaryBuild(
            stats={SecondaryStat.HEALTH: 10}
        )

        assert build.stats[SecondaryStat.HEALTH] == 10

    def test_init_empty(self):
        """Проверяет создание пустого билда."""
        build = SecondaryBuild(stats={})

        assert len(build.stats) == 0

    @pytest.mark.parametrize(
        "stat, value",
        [
            ("HEALTH", 10),
            (SecondaryStat.HEALTH, "10"),
            (SecondaryStat.HEALTH, 10.5),
            (SecondaryStat.HEALTH, True),
        ],
    )
    def test_init_invalid_types(self, stat, value):
        """Проверяет недопустимые типы."""
        with pytest.raises(TypeError):
            SecondaryBuild(stats={stat: value})

    def test_init_negative_value(self):
        """Проверяет запрет отрицательных значений."""
        with pytest.raises(ValueError):
            SecondaryBuild(
                stats={SecondaryStat.HEALTH: -1}
            )

    def test_immutable(self):
        """Проверяет неизменяемость объекта."""
        build = SecondaryBuild(
            stats={SecondaryStat.HEALTH: 10}
        )

        with pytest.raises(FrozenInstanceError):
            build.stats = {}

    def test_stats_immutable(self):
        """Проверяет неизменяемость характеристик."""
        build = SecondaryBuild(
            stats={SecondaryStat.HEALTH: 10}
        )

        with pytest.raises(TypeError):
            build.stats[SecondaryStat.HEALTH] = 20

    def test_stats_independent_from_source(self):
        """Проверяет независимость от исходного словаря."""
        stats = {SecondaryStat.HEALTH: 10}
        build = SecondaryBuild(stats)

        stats[SecondaryStat.HEALTH] = 20

        assert build.stats[SecondaryStat.HEALTH] == 10