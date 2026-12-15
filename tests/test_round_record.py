from dataclasses import FrozenInstanceError

import pytest

from metalab.action_result import ActionResult
from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.stats import SecondaryStat
from metalab.effects.effect import Effect
from metalab.round_record import PriorityRecord, RoundRecord


class TestPriorityRecord:
    """Тесты класса PriorityRecord."""

    @staticmethod
    def create_effect():
        """Создаёт тестовый эффект."""
        return Effect(
            ActionResult(SecondaryStat.HEALTH, -2),
        )

    @staticmethod
    def create_record():
        """Создаёт корректную запись приоритета."""
        return PriorityRecord(
            priority=ActionPriority.MEDIUM,
            effects_a=(),
            effects_b=(),
        )

    def test_create_priority_record(self):
        """Проверяет создание записи приоритета."""
        record = self.create_record()

        assert record.priority is ActionPriority.MEDIUM
        assert record.effects_a == ()
        assert record.effects_b == ()

    def test_priority_record_is_frozen(self):
        """Проверяет неизменяемость записи приоритета."""
        record = self.create_record()

        with pytest.raises(FrozenInstanceError):
            record.priority = ActionPriority.MEDIUM

    def test_priority_record_accepts_effects(self):
        """Проверяет хранение эффектов обеих сторон."""
        effect = self.create_effect()

        record = PriorityRecord(
            priority=ActionPriority.MEDIUM,
            effects_a=(effect,),
            effects_b=(effect,),
        )

        assert record.effects_a == (effect,)
        assert record.effects_b == (effect,)

    def test_priority_record_rejects_invalid_priority(self):
        """Проверяет ошибку при некорректном приоритете."""
        with pytest.raises(TypeError):
            PriorityRecord(
                priority="MEDIUM",
                effects_a=(),
                effects_b=(),
            )

    def test_priority_record_rejects_non_tuple_effects_a(self):
        """Проверяет ошибку, если effects_a не является кортежем."""
        with pytest.raises(TypeError):
            PriorityRecord(
                priority=ActionPriority.MEDIUM,
                effects_a=[],
                effects_b=(),
            )

    def test_priority_record_rejects_non_tuple_effects_b(self):
        """Проверяет ошибку, если effects_b не является кортежем."""
        with pytest.raises(TypeError):
            PriorityRecord(
                priority=ActionPriority.MEDIUM,
                effects_a=(),
                effects_b=[],
            )

    def test_priority_record_rejects_invalid_effects_a_element(self):
        """Проверяет ошибку при некорректном элементе effects_a."""
        with pytest.raises(TypeError):
            PriorityRecord(
                priority=ActionPriority.MEDIUM,
                effects_a=("не эффект",),
                effects_b=(),
            )

    def test_priority_record_rejects_invalid_effects_b_element(self):
        """Проверяет ошибку при некорректном элементе effects_b."""
        with pytest.raises(TypeError):
            PriorityRecord(
                priority=ActionPriority.MEDIUM,
                effects_a=(),
                effects_b=("не эффект",),
            )


class TestRoundRecord:
    """Тесты класса RoundRecord."""

    @staticmethod
    def create_snapshot():
        """Создаёт снимок состояния агента."""
        return AgentSnapshot(
            {
                SecondaryStat.HEALTH: 10,
                SecondaryStat.DAMAGE: 4,
            }
        )

    @staticmethod
    def create_priority_record():
        """Создаёт запись выполнения приоритета."""
        return PriorityRecord(
            priority=ActionPriority.MEDIUM,
            effects_a=(),
            effects_b=(),
        )

    @staticmethod
    def create_record():
        """Создаёт корректную запись раунда."""
        snapshot = TestRoundRecord.create_snapshot()

        return RoundRecord(
            round_number=1,
            agent_a_before=snapshot,
            agent_b_before=snapshot,
            plan_a=Plan(()),
            plan_b=Plan(()),
            priority_records=(),
            agent_a_after=snapshot,
            agent_b_after=snapshot,
        )

    def test_create_round_record(self):
        """Проверяет создание записи раунда."""
        record = self.create_record()

        assert record.round_number == 1
        assert isinstance(record.agent_a_before, AgentSnapshot)
        assert isinstance(record.agent_b_before, AgentSnapshot)
        assert isinstance(record.plan_a, Plan)
        assert isinstance(record.plan_b, Plan)
        assert record.priority_records == ()
        assert isinstance(record.agent_a_after, AgentSnapshot)
        assert isinstance(record.agent_b_after, AgentSnapshot)

    def test_round_record_is_frozen(self):
        """Проверяет неизменяемость записи раунда."""
        record = self.create_record()

        with pytest.raises(FrozenInstanceError):
            record.round_number = 2

    def test_round_record_accepts_priority_records(self):
        """Проверяет хранение записей выполнения приоритетов."""
        priority_record = self.create_priority_record()
        snapshot = self.create_snapshot()

        record = RoundRecord(
            round_number=1,
            agent_a_before=snapshot,
            agent_b_before=snapshot,
            plan_a=Plan(()),
            plan_b=Plan(()),
            priority_records=(priority_record,),
            agent_a_after=snapshot,
            agent_b_after=snapshot,
        )

        assert record.priority_records == (priority_record,)

    @pytest.mark.parametrize("round_number", ["1", 1.5, None, True])
    def test_round_record_rejects_invalid_round_number(self, round_number):
        """Проверяет отклонение некорректного номера раунда."""
        snapshot = self.create_snapshot()

        with pytest.raises(TypeError):
            RoundRecord(
                round_number=round_number,
                agent_a_before=snapshot,
                agent_b_before=snapshot,
                plan_a=Plan(()),
                plan_b=Plan(()),
                priority_records=(),
                agent_a_after=snapshot,
                agent_b_after=snapshot,
            )

    @pytest.mark.parametrize(
        "field",
        [
            "agent_a_before",
            "agent_b_before",
            "agent_a_after",
            "agent_b_after",
        ],
    )
    def test_round_record_rejects_invalid_snapshot(self, field):
        """Проверяет отклонение некорректных снимков состояния."""
        record_data = {
            "round_number": 1,
            "agent_a_before": self.create_snapshot(),
            "agent_b_before": self.create_snapshot(),
            "plan_a": Plan(()),
            "plan_b": Plan(()),
            "priority_records": (),
            "agent_a_after": self.create_snapshot(),
            "agent_b_after": self.create_snapshot(),
        }
        record_data[field] = "не снимок"

        with pytest.raises(TypeError):
            RoundRecord(**record_data)

    @pytest.mark.parametrize("field", ["plan_a", "plan_b"])
    def test_round_record_rejects_invalid_plan(self, field):
        """Проверяет отклонение некорректного плана."""
        record_data = {
            "round_number": 1,
            "agent_a_before": self.create_snapshot(),
            "agent_b_before": self.create_snapshot(),
            "plan_a": Plan(()),
            "plan_b": Plan(()),
            "priority_records": (),
            "agent_a_after": self.create_snapshot(),
            "agent_b_after": self.create_snapshot(),
        }
        record_data[field] = "не план"

        with pytest.raises(TypeError):
            RoundRecord(**record_data)

    def test_round_record_rejects_non_tuple_priority_records(self):
        """Проверяет отклонение списка вместо кортежа приоритетов."""
        with pytest.raises(TypeError):
            RoundRecord(
                round_number=1,
                agent_a_before=self.create_snapshot(),
                agent_b_before=self.create_snapshot(),
                plan_a=Plan(()),
                plan_b=Plan(()),
                priority_records=[],
                agent_a_after=self.create_snapshot(),
                agent_b_after=self.create_snapshot(),
            )

    def test_round_record_rejects_invalid_priority_record(self):
        """Проверяет отклонение некорректной записи приоритета."""
        with pytest.raises(TypeError):
            RoundRecord(
                round_number=1,
                agent_a_before=self.create_snapshot(),
                agent_b_before=self.create_snapshot(),
                plan_a=Plan(()),
                plan_b=Plan(()),
                priority_records=("не запись приоритета",),
                agent_a_after=self.create_snapshot(),
                agent_b_after=self.create_snapshot(),
            )
