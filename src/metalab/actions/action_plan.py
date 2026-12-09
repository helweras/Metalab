from dataclasses import dataclass
from metalab.actions.planned_action import PlannedAction



@dataclass(frozen=True)
class ActionPlan:
    planed_actions: tuple[PlannedAction, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.planed_actions, tuple):
            raise TypeError("Действия должны быть представлены кортежем")

        if not all(isinstance(planed_action, PlannedAction) for planed_action in self.planed_actions):
            raise TypeError("План может содержать только PlannedAction")