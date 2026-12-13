from enum import Enum

from metalab.build.stats import PrimaryStat, SecondaryStat


class TestPrimaryStat:
    """Тесты первичных характеристик."""

    def test_is_enum(self):
        """Проверяет тип перечисления."""
        assert issubclass(PrimaryStat, Enum)

    def test_members(self):
        """Проверяет состав перечисления."""
        assert set(PrimaryStat) == {
            PrimaryStat.AGILITY,
            PrimaryStat.STRENGTH,
            PrimaryStat.ENDURANCE,
        }


class TestSecondaryStat:
    """Тесты вторичных характеристик."""

    def test_is_enum(self):
        """Проверяет тип перечисления."""
        assert issubclass(SecondaryStat, Enum)

    def test_members(self):
        """Проверяет состав перечисления."""
        assert set(SecondaryStat) == {
            SecondaryStat.ARMOR,
            SecondaryStat.ACCURACY,
            SecondaryStat.PERCEPTION,
            SecondaryStat.DAMAGE,
            SecondaryStat.ATHLETICISM,
            SecondaryStat.HEALTH,
        }
