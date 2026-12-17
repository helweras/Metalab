from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from metalab.build.stats import SecondaryStat
from metalab.effects.active_effect_snapshot import ActiveEffectSnapshot


@dataclass(frozen=True)
class AgentSnapshot:
    state: Mapping[SecondaryStat, int]
    active_effects: tuple[ActiveEffectSnapshot, ...]

    def __post_init__(self):
        object.__setattr__(self, "state", MappingProxyType(dict(self.state)))
