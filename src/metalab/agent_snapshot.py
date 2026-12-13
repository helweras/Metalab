from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from metalab.build.stats import SecondaryStat


@dataclass(frozen=True)
class AgentSnapshot:
    attributes: Mapping[SecondaryStat, int]

    def __post_init__(self):
        object.__setattr__(self, "attributes", MappingProxyType(dict(self.attributes)))
