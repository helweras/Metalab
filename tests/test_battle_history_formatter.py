from unittest.mock import Mock

import pytest

from metalab.agent_snapshot import AgentSnapshot
from metalab.battle_history_formatter import BattleHistoryFormatter
from metalab.battle_result import BattleResult
from metalab.battle_outcome import BattleOutcome
from metalab.build.primary_build import PrimaryBuild
from metalab.build.stats import PrimaryStat, SecondaryStat
from metalab.round_record import RoundRecord
from metalab.priority_record import PriorityRecord
from metalab.tournament_participant import TournamentParticipant
from metalab.actions.action_priority import ActionPriority


@pytest.fixture
def formatter():
    """Создаёт форматтер истории боя."""
    return BattleHistoryFormatter()


@pytest.fixture
def snapshot():
    """Создаёт снимок состояния агента."""
    return AgentSnapshot(
        state={
            SecondaryStat.HEALTH: 100,
            SecondaryStat.DAMAGE: 20,
        },
        active_effects=(),
    )


@pytest.fixture
def primary_build():
    """Создаёт билд первичных характеристик."""
    return PrimaryBuild(
        {
            PrimaryStat.AGILITY: 10,
            PrimaryStat.STRENGTH: 20,
            PrimaryStat.ENDURANCE: 30,
        }
    )


@pytest.fixture
def participant(primary_build):
    """Создаёт тестового участника с необходимыми атрибутами."""
    participant = Mock(spec=TournamentParticipant)
    participant.name = "Test Agent"
    participant.model_name = "Test Model"
    participant.primary_build = primary_build
    return participant


@pytest.fixture
def battle_result(snapshot):
    """Создаёт тестовый результат боя без истории раундов."""
    result = Mock(spec=BattleResult)
    result.outcome = BattleOutcome.A_WON
    result.rounds_played = 0
    result.agent_a_state = snapshot
    result.agent_b_state = snapshot
    result.history = Mock()
    result.history.rounds = ()
    return result


class TestBattleHistoryFormatter:
    """Тесты форматтера истории боя."""

    def test_format_empty_history(
        self, formatter, battle_result, participant
    ):
        """Проверяет форматирование результата без истории раундов."""
        output = formatter.format(
            battle_result,
            participant,
            participant,
        )

        assert "РЕЗУЛЬТАТ БОЯ" in output
        assert "A_WON" in output
        assert "Раундов проведено: 0" in output
        assert "Test Agent" in output
        assert "Test Model" in output
        assert "История боя пуста." in output

    @pytest.mark.parametrize(
        ("field", "invalid_value"),
        [
            ("result", object()),
            ("participant_a", object()),
            ("participant_b", object()),
        ],
    )
    def test_format_rejects_invalid_arguments(
        self,
        formatter,
        battle_result,
        participant,
        field,
        invalid_value,
    ):
        """Проверяет отклонение аргументов неправильного типа."""
        arguments = {
            "result": battle_result,
            "participant_a": participant,
            "participant_b": participant,
        }
        arguments[field] = invalid_value

        with pytest.raises(TypeError):
            formatter.format(**arguments)

    def test_format_primary_build(
        self, formatter, primary_build
    ):
        """Проверяет форматирование первичных характеристик."""
        output = formatter._format_primary_build(primary_build)

        assert output == (
            "AGILITY=10, STRENGTH=20, ENDURANCE=30"
        )

    def test_format_primary_build_rejects_invalid_type(self, formatter):
        """Проверяет отклонение билда неправильного типа."""
        with pytest.raises(TypeError):
            formatter._format_primary_build(object())

    def test_format_snapshot(self, formatter, snapshot):
        """Проверяет форматирование снимка состояния."""
        output = formatter._format_snapshot(snapshot)

        assert output == "HEALTH=100, DAMAGE=20"

    def test_format_snapshot_rejects_invalid_type(self, formatter):
        """Проверяет отклонение снимка неправильного типа."""
        with pytest.raises(TypeError):
            formatter._format_snapshot(object())

    def test_format_effects_with_empty_tuple(self, formatter):
        """Проверяет форматирование пустого набора эффектов."""
        assert formatter._format_effects(()) == "Нет"

    def test_format_effects_rejects_non_tuple(self, formatter):
        """Проверяет отклонение списка вместо кортежа эффектов."""
        with pytest.raises(TypeError):
            formatter._format_effects([])

    def test_format_effects_rejects_invalid_effect(self, formatter):
        """Проверяет отклонение элементов неправильного типа."""
        with pytest.raises(TypeError):
            formatter._format_effects((object(),))

    def test_format_priority(self, formatter, participant):
        """Проверяет форматирование результатов приоритета."""
        record = Mock(spec=PriorityRecord)
        record.priority = ActionPriority.HIGH
        record.effects_a = ()
        record.effects_b = ()

        output = formatter._format_priority(
            record,
            participant,
            participant,
        )

        assert output[2] == "  Эффекты агента А — Test Agent:"
        assert output[3] == "    Нет"
        assert output[4] == "  Эффекты агента Б — Test Agent:"
        assert output[5] == "    Нет"

    def test_format_round_rejects_invalid_type(
        self, formatter, participant
    ):
        """Проверяет отклонение записи раунда неправильного типа."""
        with pytest.raises(TypeError):
            formatter._format_round(
                object(),
                participant,
                participant,
            )

    def test_format_round(
        self, formatter, participant, snapshot
    ):
        """Проверяет форматирование записи раунда."""
        record = Mock(spec=RoundRecord)
        record.round_number = 1
        record.agent_a_before = snapshot
        record.agent_b_before = snapshot
        record.agent_a_after = snapshot
        record.agent_b_after = snapshot
        record.plan_a = Mock()
        record.plan_a.name = "Attack"
        record.plan_a.planned_actions = ()
        record.plan_b = Mock()
        record.plan_b.name = "Defense"
        record.plan_b.planned_actions = ()
        record.priority_records = ()

        output = formatter._format_round(
            record,
            participant,
            participant,
        )

        assert "РАУНД 1" in output[0]
        assert "СОСТОЯНИЕ В НАЧАЛЕ РАУНДА" in output
        assert "ПЛАН Агент А — Test Agent ---- Attack" in output
        assert "ПЛАН Агент Б — Test Agent ---- Defense" in output
        assert "СОСТОЯНИЕ ПОСЛЕ РАУНДА" in output