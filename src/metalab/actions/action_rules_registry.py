from metalab.actions.action_rules.self_damage import SelfDamageRules
from metalab.actions.action_rules.down_armor import DownArmorRules
from metalab.actions.action_rules.attack_rules.high_attack import HighAttackRules
from metalab.actions.action_rules.attack_rules.low_attack import LowAttackRules
from metalab.actions.action_rules.up_armor import UpArmorRules
from metalab.actions.action_rules.attack_rules.attack import AttackRules

from metalab.actions.action_rules.base import ActionRules
from metalab.actions.action_type import ActionType


class ActionRulesRegistry:
    def __init__(self) -> None:
        self.__rules: dict[ActionType, ActionRules] = {
            ActionType.ATTACK: AttackRules(),
            ActionType.DOWN_ARMOR: DownArmorRules(),
            ActionType.HIGH_ATTACK: HighAttackRules(),
            ActionType.LOW_ATTACK: LowAttackRules(),
            ActionType.UP_ARMOR: UpArmorRules(),
            ActionType.SELF_DAMAGE: SelfDamageRules(),

        }

    def get(self, action_type: ActionType) -> ActionRules:
        return self.__rules[action_type]
