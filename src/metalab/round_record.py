
from dataclasses import dataclass

from metalab.actions.plan import Plan
from metalab.actions.action_priority import ActionPriority
from metalab.effect import Effect
from metalab.agent_snapshot import AgentSnapshot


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


@dataclass(frozen=True)
class RoundRecord:
    """Хранит данные одного завершённого раунда."""

    round_number: int

    agent_a_before: AgentSnapshot
    agent_b_before: AgentSnapshot

    plan_a: Plan
    plan_b: Plan

    priority_records: tuple[PriorityRecord, ...]

    agent_a_after: AgentSnapshot
    agent_b_after: AgentSnapshot

    def __post_init__(self) -> None:
        """Проверяет корректность данных записи раунда."""
        if not isinstance(self.round_number, int) or isinstance(
            self.round_number, bool
        ):
            raise TypeError("round_number должен быть целым числом")

        if not isinstance(self.agent_a_before, AgentSnapshot):
            raise TypeError("agent_a_before должен иметь тип AgentSnapshot")

        if not isinstance(self.agent_b_before, AgentSnapshot):
            raise TypeError("agent_b_before должен иметь тип AgentSnapshot")

        if not isinstance(self.plan_a, Plan):
            raise TypeError("plan_a должен иметь тип Plan")

        if not isinstance(self.plan_b, Plan):
            raise TypeError("plan_b должен иметь тип Plan")

        if not isinstance(self.priority_records, tuple):
            raise TypeError("priority_records должен быть кортежем")

        if not all(
            isinstance(record, PriorityRecord)
            for record in self.priority_records
        ):
            raise TypeError(
                "Все элементы priority_records должны иметь тип PriorityRecord"
            )

        if not isinstance(self.agent_a_after, AgentSnapshot):
            raise TypeError("agent_a_after должен иметь тип AgentSnapshot")

        if not isinstance(self.agent_b_after, AgentSnapshot):
            raise TypeError("agent_b_after должен иметь тип AgentSnapshot")
