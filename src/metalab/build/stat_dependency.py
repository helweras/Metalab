from dataclasses import dataclass

from metalab.build.stats import PrimaryStat, SecondaryStat


@dataclass(frozen=True)
class StatDependency:
    source: PrimaryStat
    target: SecondaryStat
    coefficient: int
    multiplier: int = 1