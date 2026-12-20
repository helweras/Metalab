from unittest.mock import Mock

import pytest

from metalab.action_result import ActionResult
from metalab.agent import Agent
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat
from metalab.effects.active_effect import ActiveEffect
from metalab.effects.active_effect_snapshot import ActiveEffectSnapshot
from metalab.action_result import ActionResult
from metalab.effects.effect import PeriodicEffect
from metalab.target import Target



@pytest.fixture
def build():
    """Создаёт билд агента со всеми вторичными характеристиками."""
    return SecondaryBuild(
        {
            SecondaryStat.HEALTH: 100,
            SecondaryStat.DAMAGE: 20,
            SecondaryStat.ARMOR: 10,
        }
    )


@pytest.fixture
def agent(build):
    """Создаёт агента с тестовым билдом."""
    return Agent(build)


class TestAgent:
    """Тесты агента."""

    def test_init_with_invalid_build_type(self):
        """Проверяет отклонение билда неправильного типа."""
        with pytest.raises(TypeError):
            Agent({SecondaryStat.HEALTH: 100})

    def test_init_without_health(self):
        """Проверяет обязательное наличие здоровья в билде."""
        build = SecondaryBuild({SecondaryStat.DAMAGE: 20})

        with pytest.raises(ValueError, match="HEALTH"):
            Agent(build)

    def test_init_preserves_build(self, build):
        """Проверяет сохранение исходного билда."""
        agent = Agent(build)

        assert agent.build is build

    def test_is_alive_when_health_is_positive(self, agent):
        """Проверяет, что агент с положительным здоровьем жив."""
        assert agent.is_alive is True

    @pytest.mark.parametrize("health", [0, -1])
    def test_is_not_alive_when_health_is_not_positive(self, agent, health):
        """Проверяет смерть агента при неположительном здоровье."""
        agent.apply_action_result(
            ActionResult(SecondaryStat.HEALTH, health - 100)
        )

        assert agent.is_alive is False

    def test_snapshot_returns_agent_snapshot(self, agent):
        """Проверяет создание снимка состояния агента."""
        snapshot = agent.snapshot

        assert isinstance(snapshot, AgentSnapshot)
        assert snapshot.state[SecondaryStat.HEALTH] == 100
        assert snapshot.state[SecondaryStat.DAMAGE] == 20
        assert snapshot.active_effects == ()

    def test_snapshot_is_independent_from_agent(self, agent):
        """Проверяет независимость снимка от последующих изменений агента."""
        snapshot = agent.snapshot

        agent.apply_action_result(
            ActionResult(SecondaryStat.HEALTH, -30)
        )

        assert snapshot.state[SecondaryStat.HEALTH] == 100
        assert agent.snapshot.state[SecondaryStat.HEALTH] == 70

    def test_active_effects_returns_tuple(self, agent):
        """Проверяет, что активные эффекты возвращаются в виде кортежа."""
        assert agent.active_effects == ()
        assert isinstance(agent.active_effects, tuple)

    def test_add_effect(self, agent):
        """Проверяет добавление активного эффекта."""
        effect = Mock(spec=ActiveEffect)

        agent.add_effect(effect)

        assert agent.active_effects == (effect,)

    def test_add_effect_with_invalid_type(self, agent):
        """Проверяет отклонение эффекта неправильного типа."""
        with pytest.raises(TypeError):
            agent.add_effect(object())

    def test_remove_effect(self, agent):
        """Проверяет удаление ранее добавленного эффекта."""
        effect = Mock(spec=ActiveEffect)
        agent.add_effect(effect)

        agent.remove_effect(effect)

        assert agent.active_effects == ()

    def test_remove_nonexistent_effect(self, agent):
        """Проверяет ошибку при удалении отсутствующего эффекта."""
        effect = Mock(spec=ActiveEffect)

        with pytest.raises(ValueError):
            agent.remove_effect(effect)

    def test_get_active_effects_snapshot(self, agent):
        """Проверяет создание снимков активных эффектов."""
        periodic_effect = PeriodicEffect(
            action_result=ActionResult(SecondaryStat.HEALTH, -10),
            target=Target.ENEMY,
            duration=3,
        )
        effect = ActiveEffect(
            effect=periodic_effect,
            remaining_duration=3,
        )
        agent.add_effect(effect)

        snapshots = agent.get_active_effects_snapshot()

        assert isinstance(snapshots, tuple)
        assert len(snapshots) == 1
        assert isinstance(snapshots[0], ActiveEffectSnapshot)
        assert snapshots[0].effect is periodic_effect
        assert snapshots[0].remaining_duration == 3

    def test_apply_action_result_with_invalid_type(self, agent):
        """Проверяет отклонение результата действия неправильного типа."""
        with pytest.raises(TypeError):
            agent.apply_action_result(object())

    def test_apply_action_result_with_missing_attribute(self, agent):
        """Проверяет ошибку при изменении отсутствующей характеристики."""
        with pytest.raises(ValueError, match="attribute"):
            agent.apply_action_result(
                ActionResult(SecondaryStat.ACCURACY, 10)
            )

    def test_apply_action_result_increases_attribute(self, agent):
        """Проверяет увеличение вторичной характеристики."""
        agent.apply_action_result(
            ActionResult(SecondaryStat.DAMAGE, 5)
        )

        assert agent.snapshot.state[SecondaryStat.DAMAGE] == 25

    def test_apply_action_result_decreases_attribute(self, agent):
        """Проверяет уменьшение вторичной характеристики."""
        agent.apply_action_result(
            ActionResult(SecondaryStat.DAMAGE, -5)
        )

        assert agent.snapshot.state[SecondaryStat.DAMAGE] == 15

    def test_health_cannot_exceed_max_health(self, agent):
        """Проверяет ограничение максимального здоровья."""
        agent.apply_action_result(
            ActionResult(SecondaryStat.HEALTH, 50)
        )

        assert agent.snapshot.state[SecondaryStat.HEALTH] == 100

    def test_health_can_be_decreased_below_zero(self, agent):
        """Проверяет текущее поведение при отрицательном здоровье."""
        agent.apply_action_result(
            ActionResult(SecondaryStat.HEALTH, -150)
        )

        assert agent.snapshot.state[SecondaryStat.HEALTH] == -50