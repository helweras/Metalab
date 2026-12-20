import pytest

from metalab.actions.action_rules.base import ActionRules
from metalab.agent_perspective import AgentPerspective
from metalab.target import Target


class TestActionRules:
    """Тесты абстрактного класса правил действий."""

    def test_cannot_instantiate_abstract_class(self):
        """Проверяет запрет создания экземпляра абстрактного класса."""
        with pytest.raises(TypeError):
            ActionRules()

    def test_subclass_without_implementation_is_abstract(self):
        """Проверяет обязательность реализации calculate_effects."""

        class IncompleteActionRules(ActionRules):
            """Неполная реализация правил действия."""

        with pytest.raises(TypeError):
            IncompleteActionRules()

    def test_subclass_with_implementation_can_be_instantiated(self):
        """Проверяет создание экземпляра с реализованным методом."""

        class ConcreteActionRules(ActionRules):
            """Тестовая реализация правил действия."""

            def calculate_effects(
                self,
                state: AgentPerspective,
                target: Target,
            ) -> tuple:
                """Возвращает пустой набор эффектов."""
                return ()

        rules = ConcreteActionRules()

        assert isinstance(rules, ActionRules)

    def test_calculate_effects_is_abstract(self):
        """Проверяет наличие абстрактного метода."""
        assert ActionRules.__abstractmethods__ == {"calculate_effects"}