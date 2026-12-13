from dataclasses import dataclass

from metalab.agent import Agent
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.build.build_calculator import BuildCalculator
from metalab.build_policies.build_policy import BuildPolicy
from metalab.tournament_participant import TournamentParticipant


@dataclass(frozen=True)
class AgentModel:
    """Модель, создающая участников боя."""

    name: str
    build_policy: BuildPolicy
    battle_policy: BattlePolicy

    def __post_init__(self) -> None:
        """Проверяет корректность модели."""

        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Имя модели должно быть непустой строкой")

        if not isinstance(self.build_policy, BuildPolicy):
            raise TypeError("build_policy должен быть BuildPolicy")

        if not isinstance(self.battle_policy, BattlePolicy):
            raise TypeError("battle_policy должен быть BattlePolicy")

    def create_participant(
        self,
        name: str,
        build_calculator: BuildCalculator,
    ) -> TournamentParticipant:
        """Создаёт участника с отдельной сборкой и политикой."""

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя участника должно быть непустой строкой")

        if not isinstance(build_calculator, BuildCalculator):
            raise TypeError("build_calculator должен быть BuildCalculator")

        primary_build = self.build_policy.create_build()
        secondary_build = build_calculator.calculate(primary_build)
        agent = Agent(secondary_build)
        battle_policy = self.battle_policy

        return TournamentParticipant(
            name=name,
            model_name=self.name,
            primary_build=primary_build,
            secondary_build=secondary_build,
            agent=agent,
            battle_policy=battle_policy,
        )
