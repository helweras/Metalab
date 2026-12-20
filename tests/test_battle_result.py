import pytest

from metalab.agent_snapshot import AgentSnapshot
from metalab.battle_history import BattleHistory
from metalab.battle_outcome import BattleOutcome
from metalab.battle_result import BattleResult


@pytest.fixture
def snapshot():
    """Создаёт снимок состояния агента."""
    return AgentSnapshot(state={}, active_effects=())


@pytest.fixture
def history():
    """Создаёт пустую историю боя."""
    return BattleHistory(rounds=())


@pytest.fixture
def battle_result(snapshot, history):
    """Создаёт корректный результат боя."""
    return BattleResult(
        outcome=BattleOutcome.A_WON,
        rounds_played=0,
        agent_a_state=snapshot,
        agent_b_state=snapshot,
        history=history,
    )


class TestBattleResult:
    """Тесты результата боя."""

    def test_create_battle_result(self, battle_result, snapshot, history):
        """Проверяет создание результата боя."""
        assert battle_result.outcome is BattleOutcome.A_WON
        assert battle_result.rounds_played == 0
        assert battle_result.agent_a_state is snapshot
        assert battle_result.agent_b_state is snapshot
        assert battle_result.history is history

    @pytest.mark.parametrize("outcome", [None, "A_WON", 1])
    def test_invalid_outcome(self, outcome, snapshot, history):
        """Проверяет тип outcome."""
        with pytest.raises(TypeError):
            BattleResult(outcome, 0, snapshot, snapshot, history)

    @pytest.mark.parametrize("rounds_played", [True, False, 1.5, "1"])
    def test_invalid_rounds_played_type(
        self, rounds_played, snapshot, history
    ):
        """Проверяет тип rounds_played."""
        with pytest.raises(TypeError):
            BattleResult(
                BattleOutcome.A_WON,
                rounds_played,
                snapshot,
                snapshot,
                history,
            )

    @pytest.mark.parametrize("rounds_played", [-1, -10])
    def test_negative_rounds_played(self, rounds_played, snapshot, history):
        """Проверяет запрет отрицательного количества раундов."""
        with pytest.raises(ValueError):
            BattleResult(
                BattleOutcome.A_WON,
                rounds_played,
                snapshot,
                snapshot,
                history,
            )

    @pytest.mark.parametrize("field", ["agent_a_state", "agent_b_state"])
    def test_invalid_agent_state(self, field, snapshot, history):
        """Проверяет типы снимков состояния агентов."""
        values = {
            "outcome": BattleOutcome.A_WON,
            "rounds_played": 0,
            "agent_a_state": snapshot,
            "agent_b_state": snapshot,
            "history": history,
        }
        values[field] = {}

        with pytest.raises(TypeError):
            BattleResult(**values)

    @pytest.mark.parametrize("history_value", [None, (), []])
    def test_invalid_history(self, history_value, snapshot):
        """Проверяет тип истории боя."""
        with pytest.raises(TypeError):
            BattleResult(
                BattleOutcome.A_WON,
                0,
                snapshot,
                snapshot,
                history_value,
            )

    def test_frozen(self, battle_result):
        """Проверяет неизменяемость результата боя."""
        with pytest.raises(AttributeError):
            battle_result.rounds_played = 1