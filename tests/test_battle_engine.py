from unittest.mock import Mock, call

import pytest

from metalab.agent import Agent
from metalab.battle.battle_engine import BattleEngine
from metalab.battle.effect_resolver import EffectResolver
from metalab.battle_history import BattleHistory
from metalab.battle_outcome import BattleOutcome
from metalab.battle_result import BattleResult
from metalab.battle_rules import BattleRules
from metalab.battle_settings import BattleSettings
from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat
from metalab.round_record import RoundRecord
from metalab.tournament_participant import TournamentParticipant


@pytest.fixture
def action_rules():
    """Создаёт реестр правил действий."""
    return Mock(spec=ActionRulesRegistry)


@pytest.fixture
def battle_rules():
    """Создаёт мок правил определения исхода боя."""
    return Mock(spec=BattleRules)


@pytest.fixture
def engine(action_rules, battle_rules):
    """Создаёт движок боя."""
    return BattleEngine(action_rules, battle_rules)


@pytest.fixture
def agent():
    """Создаёт агента с положительным здоровьем."""
    return Agent(
        SecondaryBuild(
            {
                SecondaryStat.HEALTH: 100,
                SecondaryStat.DAMAGE: 20,
            }
        )
    )


@pytest.fixture
def policy():
    """Создаёт мок боевой политики."""
    return Mock(spec=BattlePolicy)


@pytest.fixture
def participant(agent, policy):
    """Создаёт участника турнира."""
    participant = Mock(spec=TournamentParticipant)
    participant.agent = agent
    participant.battle_policy = policy
    return participant


@pytest.fixture
def participants(agent, policy):
    """Создаёт двух независимых участников."""
    agent_b = Agent(
        SecondaryBuild(
            {
                SecondaryStat.HEALTH: 100,
                SecondaryStat.DAMAGE: 20,
            }
        )
    )

    participant_a = Mock(spec=TournamentParticipant)
    participant_a.agent = agent
    participant_a.battle_policy = policy

    participant_b = Mock(spec=TournamentParticipant)
    participant_b.agent = agent_b
    participant_b.battle_policy = policy

    return participant_a, participant_b


class TestBattleEngine:
    """Тесты движка боя."""

    def test_init_with_invalid_action_rules(self, battle_rules):
        """Проверяет отклонение реестра неправильного типа."""
        with pytest.raises(TypeError):
            BattleEngine(object(), battle_rules)

    def test_init_with_invalid_battle_rules(self, action_rules):
        """Проверяет отклонение правил боя неправильного типа."""
        with pytest.raises(TypeError):
            BattleEngine(action_rules, object())

    def test_init_creates_round_resolver(
        self, action_rules, battle_rules
    ):
        """Проверяет создание обработчика раундов."""
        engine = BattleEngine(action_rules, battle_rules)

        assert engine._BattleEngine__round_resolver is not None
        assert engine._BattleEngine__battle_rules is battle_rules

    @pytest.mark.parametrize(
        ("participant_a", "participant_b"),
        [
            (object(), Mock(spec=TournamentParticipant)),
            (Mock(spec=TournamentParticipant), object()),
        ],
    )
    def test_start_battle_rejects_invalid_participant(
        self, engine, participant_a, participant_b
    ):
        """Проверяет отклонение участников неправильного типа."""
        with pytest.raises(TypeError):
            engine.start_battle(participant_a, participant_b)

    def test_start_battle_rejects_same_participant(
        self, engine, participant
    ):
        """Проверяет запрет боя участника с самим собой."""
        with pytest.raises(ValueError):
            engine.start_battle(participant, participant)

    def test_start_battle_finishes_without_rounds(
        self, engine, battle_rules, participants
    ):
        """Проверяет завершение боя до начала первого раунда."""
        participant_a, participant_b = participants
        battle_rules.determine_outcome.return_value = BattleOutcome.A_WON

        result = engine.start_battle(participant_a, participant_b)

        assert isinstance(result, BattleResult)
        assert result.outcome is BattleOutcome.A_WON
        assert result.rounds_played == 0
        assert isinstance(result.history, BattleHistory)
        assert result.history.rounds == ()
        battle_rules.determine_outcome.assert_called_once_with(
            agent_a_alive=True,
            agent_b_alive=True,
            current_round=0,
        )

    def test_start_battle_resolves_one_round(
        self, engine, battle_rules, participants
    ):
        """Проверяет проведение одного раунда."""
        participant_a, participant_b = participants
        round_record = Mock(spec=RoundRecord)
        round_record.round_number = 1

        battle_rules.determine_outcome.side_effect = [
            None,
            BattleOutcome.A_WON,
        ]

        round_resolver = Mock()
        round_resolver.resolve.return_value = round_record
        engine._BattleEngine__round_resolver = round_resolver

        result = engine.start_battle(participant_a, participant_b)

        assert result.outcome is BattleOutcome.A_WON
        assert result.rounds_played == 1
        assert result.history.rounds == (round_record,)

        round_resolver.resolve.assert_called_once_with(
            round_number=1,
            agent_a=participant_a.agent,
            agent_b=participant_b.agent,
            policy_a=participant_a.battle_policy,
            policy_b=participant_b.battle_policy,
        )

        assert battle_rules.determine_outcome.call_count == 2

    def test_start_battle_resolves_multiple_rounds(
        self, engine, battle_rules, participants
    ):
        """Проверяет проведение нескольких раундов."""
        participant_a, participant_b = participants
        round_record = Mock(spec=RoundRecord)
        round_record_1 = Mock(spec=RoundRecord)
        round_record.round_number = 1
        round_record_1.round_number = 1
        records = [
            Mock(spec=RoundRecord, round_number=1),
            Mock(spec=RoundRecord, round_number=2),
        ]

        battle_rules.determine_outcome.side_effect = [
            None,
            None,
            BattleOutcome.B_WON,
        ]

        round_resolver = Mock()
        round_resolver.resolve.side_effect = records
        engine._BattleEngine__round_resolver = round_resolver

        result = engine.start_battle(participant_a, participant_b)

        assert result.rounds_played == 2
        assert result.outcome is BattleOutcome.B_WON
        assert result.history.rounds == tuple(records)

        assert round_resolver.resolve.call_args_list == [
            call(
                round_number=1,
                agent_a=participant_a.agent,
                agent_b=participant_b.agent,
                policy_a=participant_a.battle_policy,
                policy_b=participant_b.battle_policy,
            ),
            call(
                round_number=2,
                agent_a=participant_a.agent,
                agent_b=participant_b.agent,
                policy_a=participant_a.battle_policy,
                policy_b=participant_b.battle_policy,
            ),
        ]

    def test_start_battle_returns_final_agent_snapshots(
        self, engine, battle_rules, participants
    ):
        """Проверяет сохранение финального состояния обоих агентов."""
        participant_a, participant_b = participants
        battle_rules.determine_outcome.return_value = BattleOutcome.A_WON

        result = engine.start_battle(participant_a, participant_b)

        assert result.agent_a_state == participant_a.agent.snapshot
        assert result.agent_b_state == participant_b.agent.snapshot
