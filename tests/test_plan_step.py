import pytest

from metalab.actions.action import Action
from metalab.actions.action_type import ActionType
from metalab.target import Target
from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan_step import PlanStep


@pytest.fixture
def action():
    """Создаёт действие."""
    return Action(action_type=ActionType.ATTACK, target=Target.ENEMY)


@pytest.fixture
def plan_step(action):
    """Создаёт корректный шаг плана."""
    return PlanStep(
        action=action,
        priority=ActionPriority.HIGH,
    )


class TestPlanStep:
    """Тесты шага плана."""

    def test_create_plan_step(self, plan_step, action):
        """Проверяет создание шага плана."""
        assert plan_step.action is action
        assert plan_step.priority is ActionPriority.HIGH

    def test_frozen(self, plan_step):
        """Проверяет неизменяемость шага плана."""
        with pytest.raises(AttributeError):
            plan_step.priority = ActionPriority.LOW