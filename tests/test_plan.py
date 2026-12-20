import pytest

from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep


@pytest.fixture
def plan_step():
    """Создаёт шаг плана."""
    return PlanStep(
        action=None,
        priority=ActionPriority.HIGH,
    )


@pytest.fixture
def plan(plan_step):
    """Создаёт корректный план."""
    return Plan(
        name="Test Plan",
        planned_actions=(plan_step,),
    )


class TestPlan:
    """Тесты плана."""

    def test_create_plan(self, plan, plan_step):
        """Проверяет создание плана."""
        assert plan.name == "Test Plan"
        assert plan.planned_actions == (plan_step,)

    def test_create_empty_plan(self):
        """Проверяет создание пустого плана."""
        plan = Plan(name="Empty Plan", planned_actions=())

        assert plan.name == "Empty Plan"
        assert plan.planned_actions == ()

    @pytest.mark.parametrize(
        "planned_actions",
        [None, [], "invalid"],
    )
    def test_invalid_planned_actions_type(self, planned_actions):
        """Проверяет тип коллекции действий."""
        with pytest.raises(TypeError):
            Plan("Test Plan", planned_actions)

    def test_invalid_planned_action_element(self):
        """Проверяет типы элементов плана."""
        with pytest.raises(TypeError):
            Plan("Test Plan", (object(),))

    def test_get_actions_by_priority(self, plan_step):
        """Проверяет получение действий по приоритету."""
        plan = Plan("Test Plan", (plan_step,))

        result = plan.get_actions_by_priority(ActionPriority.HIGH)

        assert result == (plan_step,)

    def test_get_actions_by_empty_priority(self, plan_step):
        """Проверяет отсутствие действий с другим приоритетом."""
        plan = Plan("Test Plan", (plan_step,))

        result = plan.get_actions_by_priority(ActionPriority.LOW)

        assert result == ()

    def test_frozen(self, plan):
        """Проверяет неизменяемость плана."""
        with pytest.raises(AttributeError):
            plan.name = "Changed Plan"