import pytest

from metalab.action_result import ActionResult
from metalab.effects.effect import (
    Effect,
    InstantEffect,
    PersistentEffect,
    PeriodicEffect,
)
from metalab.target import Target
from metalab.build.stats import SecondaryStat


@pytest.fixture
def action_result():
    """Создаёт результат действия."""
    return ActionResult(
        attribute=SecondaryStat.HEALTH,
        value=-10,
    )


@pytest.fixture
def effect_data(action_result):
    """Возвращает общие аргументы эффекта."""
    return {
        "action_result": action_result,
        "target": Target.ENEMY,
    }


class TestEffect:
    """Тесты базовой модели эффекта."""

    def test_create_effect(self, effect_data, action_result):
        """Проверяет создание эффекта."""
        effect = Effect(**effect_data)

        assert effect.action_result is action_result
        assert effect.target is Target.ENEMY

    @pytest.mark.parametrize("action_result", [None, "invalid", 1])
    def test_invalid_action_result(self, effect_data, action_result):
        """Проверяет тип результата действия."""
        effect_data["action_result"] = action_result

        with pytest.raises(TypeError):
            Effect(**effect_data)

    @pytest.mark.parametrize("target", [None, "ENEMY", 1])
    def test_invalid_target(self, effect_data, target):
        """Проверяет тип цели эффекта."""
        effect_data["target"] = target

        with pytest.raises(TypeError):
            Effect(**effect_data)

    def test_frozen(self, effect_data):
        """Проверяет неизменяемость эффекта."""
        effect = Effect(**effect_data)

        with pytest.raises(AttributeError):
            effect.target = Target.SELF


class TestInstantEffect:
    """Тесты мгновенного эффекта."""

    def test_create_instant_effect(self, effect_data):
        """Проверяет создание мгновенного эффекта."""
        effect = InstantEffect(**effect_data)

        assert isinstance(effect, Effect)
        assert effect.target is Target.ENEMY


class TestPersistentEffect:
    """Тесты длительного эффекта."""

    def test_create_persistent_effect(self, effect_data):
        """Проверяет создание длительного эффекта."""
        effect = PersistentEffect(**effect_data, duration=3)

        assert isinstance(effect, Effect)
        assert effect.duration == 3

    def test_create_reversal_result(self, action_result, effect_data):
        """Проверяет создание обратного результата эффекта."""
        effect = PersistentEffect(**effect_data, duration=3)

        reversal = effect.create_reversal_result()

        assert reversal.attribute is action_result.attribute
        assert reversal.value == -action_result.value

    def test_create_reversal_result_with_negative_value(self):
        """Проверяет инверсию отрицательного значения."""
        result = ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=-15,
        )
        effect = PersistentEffect(
            action_result=result,
            target=Target.ENEMY,
            duration=2,
        )

        assert effect.create_reversal_result().value == 15


class TestPeriodicEffect:
    """Тесты периодического эффекта."""

    def test_create_periodic_effect(self, effect_data):
        """Проверяет создание периодического эффекта."""
        effect = PeriodicEffect(**effect_data, duration=3)

        assert isinstance(effect, Effect)
        assert effect.duration == 3