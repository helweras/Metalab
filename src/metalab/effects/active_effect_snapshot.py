from dataclasses import dataclass

from metalab.effects.effect import PersistentEffect, PeriodicEffect


@dataclass(frozen=True)
class ActiveEffectSnapshot:
    """Неизменяемый снимок состояния активного длительного эффекта."""

    effect: PersistentEffect | PeriodicEffect
    remaining_duration: int

    def __post_init__(self) -> None:
        if not isinstance(
            self.effect, (PersistentEffect, PeriodicEffect)
        ):
            raise TypeError("effect должен быть длительным эффектом")

        if (
            not isinstance(self.remaining_duration, int)
            or isinstance(self.remaining_duration, bool)
            or self.remaining_duration < 1
        ):
            raise ValueError(
                "remaining_duration должен быть положительным целым"
            )