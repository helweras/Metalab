from dataclasses import dataclass
from metalab.planed_action import PlanedAction



@dataclass(frozen=True)
class ActionPlan:
    planed_actions: tuple[PlanedAction, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.planed_actions, tuple):
            raise TypeError("Действия должны быть представлены кортежем")

        if not all(isinstance(planed_action, PlanedAction) for planed_action in self.planed_actions):
            raise TypeError("План может содержать только PlanedAction")