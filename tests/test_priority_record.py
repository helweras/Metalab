import pytest

from metalab.actions.action_priority import ActionPriority
from metalab.action_result import ActionResult
from metalab.build.stats import SecondaryStat
from metalab.effects.effect import Effect
from metalab.priority_record import PriorityRecord
from metalab.target import Target


@pytest.fixture
def effect():
    """Создаёт эффект."""
    return Effect(
        action_result=ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=-10,
        ),
        target=Target.ENEMY,
    )


@pytest.fixture
def priority_record():
    """Создаёт корректную запись приоритета."""
    return PriorityRecord(
        priority=ActionPriority.HIGH,
        effects_a=(),
        effects_b=(),
    )


class TestPriorityRecord:
    """Тесты записи приоритета."""

    def test_create_priority_record(self, priority_record):
        """Проверяет создание записи приоритета."""
        assert priority_record.priority is ActionPriority.HIGH
        assert priority_record.effects_a == ()
        assert priority_record.effects_b == ()

    @pytest.mark.parametrize("priority", [None, "HIGH", 1])
    def test_invalid_priority(self, priority):
        """Проверяет тип приоритета."""
        with pytest.raises(TypeError):
            PriorityRecord(priority, (), ())

    @pytest.mark.parametrize("field", ["effects_a", "effects_b"])
    def test_invalid_effects_type(self, field):
        """Проверяет, что набор эффектов является кортежем."""
        values = {
            "priority": ActionPriority.HIGH,
            "effects_a": (),
            "effects_b": (),
        }
        values[field] = []

        with pytest.raises(TypeError):
            PriorityRecord(**values)

    @pytest.mark.parametrize("field", ["effects_a", "effects_b"])
    def test_invalid_effect_element(self, field):
        """Проверяет типы элементов наборов эффектов."""
        values = {
            "priority": ActionPriority.HIGH,
            "effects_a": (),
            "effects_b": (),
        }
        values[field] = (object(),)

        with pytest.raises(TypeError):
            PriorityRecord(**values)

    def test_create_priority_record_with_effects(self, effect):
        """Проверяет создание записи с эффектами."""
        record = PriorityRecord(
            priority=ActionPriority.HIGH,
            effects_a=(effect,),
            effects_b=(effect,),
        )

        assert record.effects_a == (effect,)
        assert record.effects_b == (effect,)

    def test_frozen(self, priority_record):
        """Проверяет неизменяемость записи приоритета."""
        with pytest.raises(AttributeError):
            priority_record.priority = ActionPriority.LOW