from dataclasses import FrozenInstanceError

import pytest

from metalab.build.primary_build import PrimaryBuild
from metalab.build.stats import PrimaryStat


class TestPrimaryBuild:
    """Тесты билда первичных характеристик."""

    def test_init(self):
        """Проверяет инициализацию."""
        build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 5}
        )

        assert build.stats[PrimaryStat.STRENGTH] == 5

    def test_init_empty(self):
        """Проверяет создание пустого билда."""
        build = PrimaryBuild(stats={})

        assert len(build.stats) == 0

    @pytest.mark.parametrize(
        "stat, value",
        [
            ("STRENGTH", 5),
            (PrimaryStat.STRENGTH, "5"),
            (PrimaryStat.STRENGTH, 5.5),
            (PrimaryStat.STRENGTH, True),
        ],
    )
    def test_init_invalid_types(self, stat, value):
        """Проверяет недопустимые типы."""
        with pytest.raises(TypeError):
            PrimaryBuild(stats={stat: value})

    def test_init_negative_value(self):
        """Проверяет запрет отрицательных значений."""
        with pytest.raises(ValueError):
            PrimaryBuild(
                stats={PrimaryStat.STRENGTH: -1}
            )

    def test_immutable(self):
        """Проверяет неизменяемость объекта."""
        build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 5}
        )

        with pytest.raises(FrozenInstanceError):
            build.stats = {}

    def test_stats_immutable(self):
        """Проверяет неизменяемость характеристик."""
        build = PrimaryBuild(
            stats={PrimaryStat.STRENGTH: 5}
        )

        with pytest.raises(TypeError):
            build.stats[PrimaryStat.STRENGTH] = 10

    def test_stats_independent_from_source(self):
        """Проверяет независимость от исходного словаря."""
        stats = {PrimaryStat.STRENGTH: 5}
        build = PrimaryBuild(stats)

        stats[PrimaryStat.STRENGTH] = 10

        assert build.stats[PrimaryStat.STRENGTH] == 5