from metalab.actions.action import Action, ActionType
from metalab.agent_perspective import AgentPerspective
from metalab.target import Target
from metalab.actions.plan import Plan


class AgentStrategy:
    def __init__(self, available_actions: tuple[Plan, ...]) -> None:
        self.__available_actions = available_actions

    def choose_action(self, own_perspective: AgentPerspective) -> Action:
        action_type = self.__available_actions[0]
        if action_type == ActionType.ATTACK:
            target = Target.ENEMY
        else:
            raise ValueError(f"Unsupported action type: {action_type}")

        return Action(
            action_type=action_type,
            target=target,
        )

    def choose_plan(self, own_perspective: AgentPerspective) -> Plan:
        plan = self.__available_actions[0]
        return plan

