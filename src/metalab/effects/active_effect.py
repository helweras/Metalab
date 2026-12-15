from dataclasses import dataclass

from metalab.effects.effect import PersistentEffect, PeriodicEffect


@dataclass
@dataclass
class ActiveEffect:
    """Экземпляр активного длительного эффекта."""

    effect: PersistentEffect | PeriodicEffect
    remaining_duration: int

    def __post_init__(self) -> None:
        if not isinstance(self.effect, (PersistentEffect, PeriodicEffect)):
            raise TypeError("effect должен быть длительным эффектом")

        if (
            not isinstance(self.remaining_duration, int)
            or isinstance(self.remaining_duration, bool)
            or self.remaining_duration < 0
        ):
            raise ValueError("remaining_duration не может быть отрицательным")

    def decrease_duration(self) -> None:
        """Уменьшает оставшуюся длительность на один раунд."""
        if self.remaining_duration >= 1:
            self.remaining_duration -= 1

    def drop_duration(self) -> None:
        """Завершает действие эффекта."""
        self.remaining_duration = 0

    def restore_duration(self) -> None:
        """Восстанавливает исходную длительность эффекта."""
        self.remaining_duration = self.effect.duration

    @property
    def is_expired(self) -> bool:
        """Показывает, завершилось ли действие эффекта."""
        return self.remaining_duration == 0
