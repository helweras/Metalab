from dataclasses import dataclass
from metalab.action import Action
from metalab.action_priority import ActionPriority


@dataclass(frozen=True)
class PlanedAction:
    action: Action
    priority: ActionPriority
