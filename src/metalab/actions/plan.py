from dataclasses import dataclass

from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan_step import PlanStep


@dataclass(frozen=True)
class Plan:
    name: str
    planned_actions: tuple[PlanStep, ...]

    def get_actions_by_priority(
        self,
        priority: ActionPriority,
    ) -> tuple[PlanStep, ...]:
        return tuple(
            action for action in self.planned_actions if action.priority == priority
        )

    def __post_init__(self) -> None:
        if not isinstance(self.planned_actions, tuple):
            raise TypeError("Действия должны быть представлены кортежем")

        if not all(
            isinstance(planned_action, PlanStep)
            for planned_action in self.planned_actions
        ):
            raise TypeError("План может содержать только PlanStep")
