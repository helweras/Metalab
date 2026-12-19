import random
from collections.abc import Sequence

from metalab.actions.plan import Plan
from metalab.agent_perspective import AgentPerspective
from metalab.battle_policies.battle_policy import BattlePolicy


class RandomBattlePolicy(BattlePolicy):
    """Боевая политика, случайно выбирающая план действий."""

    def __init__(self, plans: Sequence[Plan], name: str) -> None:


        if not plans:
            raise ValueError("plans не должен быть пустым")

        if not all(isinstance(plan, Plan) for plan in plans):
            raise TypeError("Все элементы plans должны быть Plan")

        self.__plans = tuple(plans)
        self.__name = name


    @property
    def name(self) -> str:
        return self.__name

    def choose_plan(self, perspective: AgentPerspective) -> Plan:
        return random.choice(self.__plans)
