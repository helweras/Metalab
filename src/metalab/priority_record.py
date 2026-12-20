from dataclasses import dataclass

from metalab.actions.action_priority import ActionPriority
from metalab.effects.effect import Effect


@dataclass(frozen=True)
class PriorityRecord:
    """Хранит результаты выполнения одного приоритета."""

    priority: ActionPriority
    effects_a: tuple[Effect, ...]
    effects_b: tuple[Effect, ...]

    def __post_init__(self) -> None:
        """Проверяет корректность данных записи приоритета."""
        if not isinstance(self.priority, ActionPriority):
            raise TypeError("priority должен иметь тип ActionPriority")

        if not isinstance(self.effects_a, tuple):
            raise TypeError("effects_a должен быть кортежем")

        if not all(isinstance(effect, Effect) for effect in self.effects_a):
            raise TypeError("Все элементы effects_a должны иметь тип Effect")

        if not isinstance(self.effects_b, tuple):
            raise TypeError("effects_b должен быть кортежем")

        if not all(isinstance(effect, Effect) for effect in self.effects_b):
            raise TypeError("Все элементы effects_b должны иметь тип Effect")
