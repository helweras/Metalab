from dataclasses import dataclass
from metalab.actions.action import Action
from metalab.actions.action_priority import ActionPriority


@dataclass(frozen=True)
class PlannedAction:
    action: Action
    priority: ActionPriority
