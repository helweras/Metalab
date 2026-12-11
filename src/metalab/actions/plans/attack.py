from metalab.actions.action import Action
from metalab.actions.plan_step import PlanStep
from metalab.actions.action_type import ActionType
from metalab.target import Target
from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan

ATTACK = Plan(
    planned_actions=(
        PlanStep(
            action=Action(action_type=ActionType.ATTACK, target=Target.ENEMY),
            priority=ActionPriority.LOW
        ),
    )
)
