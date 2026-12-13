from abc import ABC, abstractmethod

from metalab.actions.plan import Plan
from metalab.agent_perspective import AgentPerspective


class BattlePolicy(ABC):
    """Абстрактный интерфейс боевой политики агента."""

    @abstractmethod
    def choose_plan(self, perspective: AgentPerspective) -> Plan:
        """Выбирает план действий на основе перспективы агента."""
        raise NotImplementedError
