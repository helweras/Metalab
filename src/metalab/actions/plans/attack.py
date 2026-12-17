"""Предопределённые планы боевых действий.

ATTACK:
Обычная атака противника со средним приоритетом.

CautionAttack:
Осторожная тактика: сначала повышение собственной брони,
затем атака противника и в конце снижение собственной брони.

MindlessAttack:
Безрассудная тактика: сначала нанесение урона самому себе,
затем мощная атака противника.
"""


from metalab.actions.action import Action
from metalab.actions.action_priority import ActionPriority
from metalab.actions.action_type import ActionType
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep
from metalab.target import Target

ATTACK = Plan(
    name="Обычная атака",
    planned_actions=(
        PlanStep(
            action=Action(action_type=ActionType.ATTACK, target=Target.ENEMY),
            priority=ActionPriority.MEDIUM,
        ),
    )
)

CAUTION_ATTACK = Plan(
    name="Осторожная атака",
    planned_actions=(
        PlanStep(
            action=Action(action_type=ActionType.UP_ARMOR, target=Target.SELF),
            priority=ActionPriority.HIGH,
        ),
        PlanStep(
            action=Action(action_type=ActionType.LOW_ATTACK, target=Target.ENEMY),
            priority=ActionPriority.MEDIUM,
        ),
        PlanStep(
            action=Action(action_type=ActionType.DOWN_ARMOR, target=Target.SELF),
            priority=ActionPriority.LOW,
        )
    )
)


MINDLESS_ATTACK = Plan(
    name="Безумная атака",
    planned_actions=(
        PlanStep(
            action=Action(action_type=ActionType.SELF_DAMAGE, target=Target.SELF),
            priority=ActionPriority.HIGH
        ),
        PlanStep(
            action=Action(action_type=ActionType.HIGH_ATTACK, target=Target.ENEMY),
            priority=ActionPriority.MEDIUM,
        )
    )
)