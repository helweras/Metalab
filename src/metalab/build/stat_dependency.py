from dataclasses import dataclass

from metalab.build.stats import PrimaryStat, SecondaryStat


@dataclass(frozen=True)
class StatDependency:
    """Зависимость вторичной характеристики от первичной."""

    source: PrimaryStat
    target: SecondaryStat
    coefficient: int
    multiplier: int = 1

    def __post_init__(self) -> None:
        """Проверяет корректность зависимости."""
        if not isinstance(self.source, PrimaryStat):
            raise TypeError("source должен быть PrimaryStat")

        if not isinstance(self.target, SecondaryStat):
            raise TypeError("target должен быть SecondaryStat")

        for name, value in (
            ("coefficient", self.coefficient),
            ("multiplier", self.multiplier),
        ):
            if not isinstance(value, int) or isinstance(value, bool):
                raise TypeError(f"{name} должен быть целым числом")

            if value <= 0:
                raise ValueError(f"{name} должен быть положительным")
