
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from metalab.build.stats import PrimaryStat


@dataclass(frozen=True)
class PrimaryBuild:
    stats: Mapping[PrimaryStat, int]

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "stats",
            MappingProxyType(dict(self.stats))
        )
