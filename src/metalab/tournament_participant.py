from dataclasses import dataclass

from metalab.agent import Agent
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.build.primary_build import PrimaryBuild
from metalab.build.secondary_build import SecondaryBuild


@dataclass(frozen=True)
class TournamentParticipant:
    """Конкретный участник турнира."""

    name: str
    model_name: str
    primary_build: PrimaryBuild
    secondary_build: SecondaryBuild
    agent: Agent
    battle_policy: BattlePolicy

    def __post_init__(self) -> None:
        """Проверяет корректность участника."""

        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Имя участника должно быть непустой строкой")

        if not isinstance(self.model_name, str) or not self.model_name.strip():
            raise ValueError("Имя модели должно быть непустой строкой")

        if not isinstance(self.primary_build, PrimaryBuild):
            raise TypeError("primary_build должен быть PrimaryBuild")

        if not isinstance(self.secondary_build, SecondaryBuild):
            raise TypeError("secondary_build должен быть SecondaryBuild")

        if not isinstance(self.agent, Agent):
            raise TypeError("agent должен быть Agent")

        if not isinstance(self.battle_policy, BattlePolicy):
            raise TypeError("battle_policy должен быть BattlePolicy")

        if self.agent.build != self.secondary_build:
            raise ValueError("Сборка агента не совпадает с secondary_build")
