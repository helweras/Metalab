from metalab.actions.action_rules.attack import AttackRules
from metalab.actions.action_rules.base import ActionRules
from metalab.actions.action_type import ActionType


class ActionRulesRegistry:
    def __init__(self) -> None:
        self.__rules: dict[ActionType, ActionRules] = {
            ActionType.ATTACK: AttackRules(),
        }

    def get(self, action_type: ActionType) -> ActionRules:
        return self.__rules[action_type]
