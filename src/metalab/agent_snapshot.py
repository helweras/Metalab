from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from metalab.build.stats import SecondaryStat


@dataclass(frozen=True)
class AgentSnapshot:
    state: Mapping[SecondaryStat, int]

    def __post_init__(self):
        object.__setattr__(self, "state", MappingProxyType(dict(self.state)))
