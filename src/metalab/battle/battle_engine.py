from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.agent import Agent
from metalab.battle.priority_resolver import PriorityResolver
from metalab.battle.round_resolver import RoundResolver
from metalab.battle_history import BattleHistory
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.battle_result import BattleResult
from metalab.battle_rules import BattleRules
from metalab.battle.effect_resolver import EffectResolver
from metalab.tournament_participant import TournamentParticipant


class BattleEngine:
    """Управляет жизненным циклом боя между двумя агентами."""

    def __init__(
        self,
        action_rules: ActionRulesRegistry,
        battle_rules: BattleRules,
    ) -> None:
        if not isinstance(action_rules, ActionRulesRegistry):
            raise TypeError("action_rules must be an ActionRulesRegistry")

        if not isinstance(battle_rules, BattleRules):
            raise TypeError("battle_rules must be a BattleRules")

        priority_resolver = PriorityResolver(action_rules)
        effect_resolver = EffectResolver()

        self.__round_resolver = RoundResolver(priority_resolver, effect_resolver)
        self.__battle_rules = battle_rules

    def start_battle(
            self,
            participant_a: TournamentParticipant,
            participant_b: TournamentParticipant,
    ) -> BattleResult:
        """Проводит бой между участниками и возвращает результат с историей."""

        if not isinstance(participant_a, TournamentParticipant):
            raise TypeError("participant_a должен быть TournamentParticipant")

        if not isinstance(participant_b, TournamentParticipant):
            raise TypeError("participant_b должен быть TournamentParticipant")

        if participant_a is participant_b:
            raise ValueError("Участник не может сражаться сам с собой")

        agent_a = participant_a.agent
        agent_b = participant_b.agent

        policy_a = participant_a.battle_policy
        policy_b = participant_b.battle_policy

        round_records = []
        current_round = 0

        outcome = self.__battle_rules.determine_outcome(
            agent_a_alive=agent_a.is_alive,
            agent_b_alive=agent_b.is_alive,
            current_round=current_round,
        )

        while outcome is None:
            current_round += 1

            round_record = self.__round_resolver.resolve(
                round_number=current_round,
                agent_a=agent_a,
                agent_b=agent_b,
                policy_a=policy_a,
                policy_b=policy_b,
            )

            round_records.append(round_record)

            outcome = self.__battle_rules.determine_outcome(
                agent_a_alive=agent_a.is_alive,
                agent_b_alive=agent_b.is_alive,
                current_round=current_round,
            )

        return BattleResult(
            outcome=outcome,
            rounds_played=current_round,
            agent_a_state=agent_a.snapshot,
            agent_b_state=agent_b.snapshot,
            history=BattleHistory(rounds=tuple(round_records)),
        )
