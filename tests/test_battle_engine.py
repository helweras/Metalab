
from unittest.mock import Mock

import pytest

from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.agent import Agent
from metalab.agent_snapshot import AgentSnapshot
from metalab.battle.battle_engine import BattleEngine
from metalab.battle_history import BattleHistory
from metalab.battle_outcome import BattleOutcome
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.battle_result import BattleResult
from metalab.battle_rules import BattleRules
from metalab.build.stats import SecondaryStat
from metalab.round_record import RoundRecord



class TestBattleEngine:
    @pytest.fixture
    def action_rules(self):
        return Mock(spec=ActionRulesRegistry)

    @pytest.fixture
    def battle_rules(self):
        return Mock(spec=BattleRules)

    @pytest.fixture
    def engine(self, action_rules, battle_rules):
        return BattleEngine(action_rules, battle_rules)

    @pytest.fixture
    def agent_a(self):
        agent = Mock(spec=Agent)
        agent.configure_mock(
            snapshot=AgentSnapshot({
                SecondaryStat.HEALTH: 100,
            }),
            is_alive=True,
        )
        return agent

    @pytest.fixture
    def agent_b(self):
        agent = Mock(spec=Agent)
        agent.configure_mock(
            snapshot=AgentSnapshot({
                SecondaryStat.HEALTH: 100,
            }),
            is_alive=True,
        )
        return agent

    @pytest.fixture
    def policy_a(self):
        return Mock(spec=BattlePolicy)

    @pytest.fixture
    def policy_b(self):
        return Mock(spec=BattlePolicy)

    def test_init_with_invalid_action_rules(self, battle_rules):
        """Проверяет тип реестра правил действий."""
        with pytest.raises(TypeError):
            BattleEngine(object(), battle_rules)

    def test_init_with_invalid_battle_rules(self, action_rules):
        """Проверяет тип правил боя."""
        with pytest.raises(TypeError):
            BattleEngine(action_rules, object())

    def test_start_battle_rejects_invalid_agent_a(
        self, engine, agent_b, policy_a, policy_b
    ):
        """Проверяет тип первого участника."""
        with pytest.raises(TypeError):
            engine.start_battle(
                object(), agent_b, policy_a, policy_b
            )

    def test_start_battle_rejects_invalid_agent_b(
        self, engine, agent_a, policy_a, policy_b
    ):
        """Проверяет тип второго участника."""
        with pytest.raises(TypeError):
            engine.start_battle(
                agent_a, object(), policy_a, policy_b
            )

    def test_start_battle_rejects_invalid_policy_a(
        self, engine, agent_a, agent_b, policy_b
    ):
        """Проверяет тип первой политики."""
        with pytest.raises(TypeError):
            engine.start_battle(
                agent_a, agent_b, object(), policy_b
            )

    def test_start_battle_rejects_invalid_policy_b(
        self, engine, agent_a, agent_b, policy_a
    ):
        """Проверяет тип второй политики."""
        with pytest.raises(TypeError):
            engine.start_battle(
                agent_a, agent_b, policy_a, object()
            )

    def test_agent_cannot_fight_itself(
        self, engine, agent_a, policy_a, policy_b
    ):
        """Запрещает бой агента с самим собой."""
        with pytest.raises(ValueError):
            engine.start_battle(
                agent_a, agent_a, policy_a, policy_b
            )

    def test_battle_ends_before_first_round(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет завершение боя до первого раунда."""
        battle_rules.determine_outcome.return_value = BattleOutcome.A_WON

        result = engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        assert isinstance(result, BattleResult)
        assert result.outcome is BattleOutcome.A_WON
        assert result.rounds_played == 0
        assert isinstance(result.history, BattleHistory)
        assert len(result.history) == 0

    def test_battle_ends_after_one_round(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет завершение боя после одного раунда."""
        battle_rules.determine_outcome.side_effect = [
            None,
            BattleOutcome.A_WON,
        ]

        round_record = Mock(spec=RoundRecord)
        round_record.round_number = 1

        engine._BattleEngine__round_resolver.resolve = Mock(
            return_value=round_record
        )

        result = engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        assert result.outcome is BattleOutcome.A_WON
        assert result.rounds_played == 1
        assert len(result.history) == 1
        assert result.history.rounds[0] is round_record

    def test_battle_rules_called_with_initial_round(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет начальную проверку исхода боя."""
        battle_rules.determine_outcome.return_value = BattleOutcome.BOTH_LOST

        engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        battle_rules.determine_outcome.assert_called_once_with(
            agent_a_alive=True,
            agent_b_alive=True,
            current_round=0,
        )

    def test_battle_rules_called_after_each_round(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет проверку исхода после каждого раунда."""
        battle_rules.determine_outcome.side_effect = [
            None,
            BattleOutcome.BOTH_WON,
        ]

        round_record = Mock(spec=RoundRecord)
        round_record.round_number = 1

        engine._BattleEngine__round_resolver.resolve = Mock(
            return_value=round_record
        )

        engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        assert battle_rules.determine_outcome.call_count == 2

        assert (
            battle_rules.determine_outcome.call_args_list[1].kwargs[
                "current_round"
            ]
            == 1
        )

    def test_round_resolver_called_with_correct_arguments(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет передачу участников и политик в разрешитель раунда."""
        battle_rules.determine_outcome.side_effect = [
            None,
            BattleOutcome.A_WON,
        ]

        round_record = Mock(spec=RoundRecord)
        round_record.round_number = 1

        resolver = engine._BattleEngine__round_resolver
        resolver.resolve = Mock(return_value=round_record)

        engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        resolver.resolve.assert_called_once_with(
            round_number=1,
            agent_a=agent_a,
            agent_b=agent_b,
            policy_a=policy_a,
            policy_b=policy_b,
        )

    def test_result_contains_agent_snapshots(
        self, engine, battle_rules, agent_a, agent_b, policy_a, policy_b
    ):
        """Проверяет сохранение снимков участников в результате."""
        battle_rules.determine_outcome.return_value = BattleOutcome.A_WON

        result = engine.start_battle(
            agent_a, agent_b, policy_a, policy_b
        )

        assert result.agent_a_state is agent_a.snapshot
        assert result.agent_b_state is agent_b.snapshot