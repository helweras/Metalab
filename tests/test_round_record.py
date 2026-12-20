import pytest

from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.agent_snapshot import AgentSnapshot
from metalab.round_record import RoundRecord
from metalab.priority_record import PriorityRecord


@pytest.fixture
def snapshot():
    """Создаёт снимок состояния агента."""
    return AgentSnapshot(state={}, active_effects=())


@pytest.fixture
def plan():
    """Создаёт пустой план."""
    return Plan(
        name="Test Plan",
        planned_actions=(),
    )


@pytest.fixture
def priority_record():
    """Создаёт запись приоритета."""
    return PriorityRecord(
        priority=ActionPriority.HIGH,
        effects_a=(),
        effects_b=(),
    )


@pytest.fixture
def round_record(snapshot, plan):
    """Создаёт корректную запись раунда."""
    return RoundRecord(
        round_number=1,
        agent_a_before=snapshot,
        agent_b_before=snapshot,
        plan_a=plan,
        plan_b=plan,
        priority_records=(),
        agent_a_after=snapshot,
        agent_b_after=snapshot,
    )


class TestRoundRecord:
    """Тесты записи раунда."""

    def test_create_round_record(self, round_record, snapshot, plan):
        """Проверяет создание записи раунда."""
        assert round_record.round_number == 1
        assert round_record.agent_a_before is snapshot
        assert round_record.agent_b_before is snapshot
        assert round_record.plan_a is plan
        assert round_record.plan_b is plan
        assert round_record.priority_records == ()
        assert round_record.agent_a_after is snapshot
        assert round_record.agent_b_after is snapshot

    @pytest.mark.parametrize(
        "round_number",
        [1.5, "1", True, False],
    )
    def test_invalid_round_number_type(self, round_number, snapshot, plan):
        """Проверяет тип номера раунда."""
        with pytest.raises(TypeError):
            RoundRecord(
                round_number,
                snapshot,
                snapshot,
                plan,
                plan,
                (),
                snapshot,
                snapshot,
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
    def test_invalid_snapshot(self, field, snapshot, plan):
        """Проверяет типы снимков состояния."""
        values = {
            "round_number": 1,
            "agent_a_before": snapshot,
            "agent_b_before": snapshot,
            "plan_a": plan,
            "plan_b": plan,
            "priority_records": (),
            "agent_a_after": snapshot,
            "agent_b_after": snapshot,
        }
        values[field] = None

        with pytest.raises(TypeError):
            RoundRecord(**values)

    @pytest.mark.parametrize("field", ["plan_a", "plan_b"])
    def test_invalid_plan(self, field, snapshot, plan):
        """Проверяет типы планов."""
        values = {
            "round_number": 1,
            "agent_a_before": snapshot,
            "agent_b_before": snapshot,
            "plan_a": plan,
            "plan_b": plan,
            "priority_records": (),
            "agent_a_after": snapshot,
            "agent_b_after": snapshot,
        }
        values[field] = None

        with pytest.raises(TypeError):
            RoundRecord(**values)

    @pytest.mark.parametrize(
        "records",
        [None, [], "invalid"],
    )
    def test_invalid_priority_records_type(self, records, snapshot, plan):
        """Проверяет тип priority_records."""
        with pytest.raises(TypeError):
            RoundRecord(
                1,
                snapshot,
                snapshot,
                plan,
                plan,
                records,
                snapshot,
                snapshot,
            )

    def test_invalid_priority_record_element(self, snapshot, plan):
        """Проверяет типы элементов priority_records."""
        with pytest.raises(TypeError):
            RoundRecord(
                1,
                snapshot,
                snapshot,
                plan,
                plan,
                (object(),),
                snapshot,
                snapshot,
            )

    def test_create_round_record_with_priority_records(
        self, snapshot, plan, priority_record
    ):
        """Проверяет создание записи раунда с записями приоритетов."""
        record = RoundRecord(
            round_number=1,
            agent_a_before=snapshot,
            agent_b_before=snapshot,
            plan_a=plan,
            plan_b=plan,
            priority_records=(priority_record,),
            agent_a_after=snapshot,
            agent_b_after=snapshot,
        )

        assert record.priority_records == (priority_record,)

    def test_frozen(self, round_record):
        """Проверяет неизменяемость записи раунда."""
        with pytest.raises(AttributeError):
            round_record.round_number = 2