from dataclasses import FrozenInstanceError

import pytest

from metalab.agent_perspective import AgentPerspective
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.stats import SecondaryStat


@pytest.fixture
def own_state():
    """Создаёт снимок собственного состояния."""
    return AgentSnapshot(
        state={SecondaryStat.HEALTH: 100},
        active_effects=(),
    )


@pytest.fixture
def enemy_state():
    """Создаёт снимок состояния противника."""
    return AgentSnapshot(
        state={SecondaryStat.HEALTH: 80},
        active_effects=(),
    )


class TestAgentPerspective:
    """Тесты перспективы агента."""

    def test_creates_perspective(self, own_state, enemy_state):
        """Проверяет создание перспективы с корректными снимками."""
        perspective = AgentPerspective(own_state, enemy_state)

        assert perspective.own_state is own_state
        assert perspective.enemy_state is enemy_state

    @pytest.mark.parametrize("field", ["own_state", "enemy_state"])
    def test_rejects_invalid_snapshot(self, field, own_state, enemy_state):
        """Проверяет отклонение некорректного типа снимка."""
        values = {
            "own_state": own_state,
            "enemy_state": enemy_state,
        }
        values[field] = {}

        with pytest.raises(TypeError):
            AgentPerspective(**values)

    def test_is_frozen(self, own_state, enemy_state):
        """Проверяет невозможность изменения полей перспективы."""
        perspective = AgentPerspective(own_state, enemy_state)

        with pytest.raises(FrozenInstanceError):
            perspective.own_state = enemy_state