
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
