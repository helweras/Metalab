from metalab.actions.action import Action
from metalab.actions.action_priority import ActionPriority
from metalab.actions.action_type import ActionType
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep
from metalab.target import Target

ATTACK = Plan(
    planned_actions=(
        PlanStep(
            action=Action(action_type=ActionType.ATTACK, target=Target.ENEMY),
            priority=ActionPriority.LOW,
        ),
    )
)
