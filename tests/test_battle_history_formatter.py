import pytest

from metalab.action_result import ActionResult
from metalab.actions.action import Action
from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep
from metalab.agent_snapshot import AgentSnapshot
from metalab.battle_history import BattleHistory
from metalab.battle_history_formatter import BattleHistoryFormatter
from metalab.battle_outcome import BattleOutcome
from metalab.battle_result import BattleResult
from metalab.build.stats import SecondaryStat
from metalab.effect import Effect
from metalab.round_record import RoundRecord, PriorityRecord
from metalab.target import Target
from metalab.const.action_const import AVAILABLE_ACTIONS


class TestBattleHistoryFormatter:
    """Тесты форматирования истории боя."""

    @staticmethod
    def create_snapshot(damage=4, health=8):
        """Создаёт снимок состояния агента."""
        return AgentSnapshot({
            SecondaryStat.HEALTH: health,
            SecondaryStat.DAMAGE: damage,
        })

    @staticmethod
    def create_plan():
        """Создаёт тестовый план с одним действием."""
        return Plan((
            PlanStep(
                action=Action(AVAILABLE_ACTIONS[0], Target.ENEMY),
                priority=ActionPriority.MEDIUM,
            ),
        ))

    @staticmethod
    def create_priority_record():
        """Создаёт запись выполнения приоритета."""
        effects = (
            Effect(
                ActionResult(SecondaryStat.HEALTH, -2),
                Target.ENEMY,
            ),
        )

        return PriorityRecord(
            priority=ActionPriority.MEDIUM,
            effects_a=effects,
            effects_b=effects,
        )

    @staticmethod
    def create_record():
        """Создаёт тестовую запись завершённого раунда."""
        return RoundRecord(
            round_number=1,
            agent_a_before=TestBattleHistoryFormatter.create_snapshot(
                damage=4,
                health=8,
            ),
            agent_b_before=TestBattleHistoryFormatter.create_snapshot(
                damage=3,
                health=9,
            ),
            plan_a=TestBattleHistoryFormatter.create_plan(),
            plan_b=TestBattleHistoryFormatter.create_plan(),
            priority_records=(
                TestBattleHistoryFormatter.create_priority_record(),
            ),
            agent_a_after=TestBattleHistoryFormatter.create_snapshot(
                damage=4,
                health=6,
            ),
            agent_b_after=TestBattleHistoryFormatter.create_snapshot(
                damage=3,
                health=7,
            ),
        )

    @staticmethod
    def create_result(history=None):
        """Создаёт тестовый результат боя."""
        if history is None:
            history = BattleHistory(
                rounds=(TestBattleHistoryFormatter.create_record(),)
            )

        return BattleResult(
            outcome=BattleOutcome.A_WON,
            rounds_played=history.total_rounds,
            agent_a_state=TestBattleHistoryFormatter.create_snapshot(
                damage=4,
                health=6,
            ),
            agent_b_state=TestBattleHistoryFormatter.create_snapshot(
                damage=3,
                health=1,
            ),
            history=history,
        )

    def test_format_returns_string(self):
        """Проверяет, что форматирование возвращает строку."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert isinstance(output, str)

    def test_format_contains_battle_result(self):
        """Проверяет наличие общей информации о бое."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "РЕЗУЛЬТАТ БОЯ" in output
        assert "Исход: A_WON" in output
        assert "Раундов проведено: 1" in output

    def test_format_contains_final_agent_states(self):
        """Проверяет отображение финального состояния агентов."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "ФИНАЛЬНОЕ СОСТОЯНИЕ АГЕНТОВ" in output
        assert "Агент А: HEALTH=6, DAMAGE=4" in output
        assert "Агент Б: HEALTH=1, DAMAGE=3" in output

    def test_format_contains_round_history(self):
        """Проверяет отображение истории раундов."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "ИСТОРИЯ БОЯ" in output
        assert "РАУНД 1" in output

    def test_format_contains_initial_round_states(self):
        """Проверяет отображение состояния агентов в начале раунда."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "СОСТОЯНИЕ В НАЧАЛЕ РАУНДА" in output
        assert "Агент А: HEALTH=8, DAMAGE=4" in output
        assert "Агент Б: HEALTH=9, DAMAGE=3" in output

    def test_format_contains_plans_and_actions(self):
        """Проверяет отображение планов и действий агентов."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "ПЛАН АГЕНТА А" in output
        assert "ПЛАН АГЕНТА Б" in output
        assert f"MEDIUM: {AVAILABLE_ACTIONS[0].name} -> ENEMY" in output

    def test_format_contains_priority_records(self):
        """Проверяет отображение результатов выполнения приоритета."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "--- ПРИОРИТЕТ MEDIUM ---" in output
        assert "Эффекты агента А:" in output
        assert "Эффекты агента Б:" in output
        assert "ENEMY: HEALTH -2" in output

    def test_format_contains_final_round_states(self):
        """Проверяет отображение состояния агентов после раунда."""
        output = BattleHistoryFormatter().format(self.create_result())

        assert "СОСТОЯНИЕ ПОСЛЕ РАУНДА" in output
        assert "Агент А: HEALTH=6, DAMAGE=4" in output
        assert "Агент Б: HEALTH=7, DAMAGE=3" in output

    def test_format_empty_history(self):
        """Проверяет форматирование боя без истории раундов."""
        history = BattleHistory(rounds=())
        output = BattleHistoryFormatter().format(
            self.create_result(history)
        )

        assert "История боя пуста." in output

    def test_format_raises_type_error_for_invalid_result(self):
        """Проверяет ошибку при передаче некорректного результата."""
        with pytest.raises(TypeError):
            BattleHistoryFormatter().format("не результат боя")

    def test_format_round_returns_list(self):
        """Проверяет, что форматирование раунда возвращает список строк."""
        output = BattleHistoryFormatter()._format_round(
            self.create_record()
        )

        assert isinstance(output, list)

    def test_format_round_raises_type_error_for_invalid_record(self):
        """Проверяет ошибку при передаче некорректной записи раунда."""
        with pytest.raises(TypeError):
            BattleHistoryFormatter()._format_round("не запись раунда")

    def test_format_snapshot_returns_string(self):
        """Проверяет форматирование снимка состояния."""
        output = BattleHistoryFormatter()._format_snapshot(
            self.create_snapshot()
        )

        assert isinstance(output, str)
        assert "HEALTH=8" in output
        assert "DAMAGE=4" in output

    def test_format_snapshot_raises_type_error_for_invalid_snapshot(self):
        """Проверяет ошибку при передаче некорректного снимка."""
        with pytest.raises(TypeError):
            BattleHistoryFormatter()._format_snapshot("не снимок")

    def test_format_effects_returns_string(self):
        """Проверяет форматирование кортежа эффектов."""
        effects = self.create_priority_record().effects_a

        output = BattleHistoryFormatter()._format_effects(effects)

        assert output == "ENEMY: HEALTH -2"

    def test_format_empty_effects(self):
        """Проверяет форматирование пустого кортежа эффектов."""
        output = BattleHistoryFormatter()._format_effects(())

        assert output == "Нет"

    def test_format_effects_raises_type_error_for_invalid_type(self):
        """Проверяет ошибку при передаче не кортежа эффектов."""
        with pytest.raises(TypeError):
            BattleHistoryFormatter()._format_effects([])

    def test_format_effects_raises_type_error_for_invalid_element(self):
        """Проверяет ошибку при наличии некорректного элемента."""
        with pytest.raises(TypeError):
            BattleHistoryFormatter()._format_effects(("не эффект",))