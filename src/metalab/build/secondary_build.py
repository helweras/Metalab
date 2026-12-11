
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from metalab.build.stats import SecondaryStat


@dataclass(frozen=True)
class SecondaryBuild:
    stats: Mapping[SecondaryStat, int]

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "stats",
            MappingProxyType(dict(self.stats))
        )
