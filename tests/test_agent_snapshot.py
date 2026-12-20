from dataclasses import FrozenInstanceError

import pytest

from metalab.agent_snapshot import AgentSnapshot
from metalab.build.stats import SecondaryStat


class TestAgentSnapshot:
    """Тесты снимка состояния агента."""

    def test_creates_snapshot_with_given_state(self):
        """Проверяет сохранение переданного состояния."""
        state = {
            SecondaryStat.HEALTH: 100,
            SecondaryStat.DAMAGE: 20,
        }

        snapshot = AgentSnapshot(state=state, active_effects=())

        assert dict(snapshot.state) == state
        assert snapshot.active_effects == ()

    def test_copies_state(self):
        """Проверяет независимость снимка от исходного словаря."""
        state = {SecondaryStat.HEALTH: 100}

        snapshot = AgentSnapshot(state=state, active_effects=())

        state[SecondaryStat.HEALTH] = 50
        state[SecondaryStat.DAMAGE] = 20

        assert dict(snapshot.state) == {
            SecondaryStat.HEALTH: 100,
        }

    def test_state_is_immutable(self):
        """Проверяет невозможность изменения состояния снимка."""
        snapshot = AgentSnapshot(
            state={SecondaryStat.HEALTH: 100},
            active_effects=(),
        )

        with pytest.raises(TypeError):
            snapshot.state[SecondaryStat.HEALTH] = 50

    def test_snapshot_is_frozen(self):
        """Проверяет невозможность переназначения полей снимка."""
        snapshot = AgentSnapshot(
            state={SecondaryStat.HEALTH: 100},
            active_effects=(),
        )

        with pytest.raises(FrozenInstanceError):
            snapshot.state = {}

    def test_creates_snapshot_with_empty_state(self):
        """Проверяет создание снимка с пустым состоянием."""
        snapshot = AgentSnapshot(state={}, active_effects=())

        assert dict(snapshot.state) == {}

    def test_preserves_active_effects(self):
        """Проверяет сохранение переданного набора активных эффектов."""
        active_effects = ()

        snapshot = AgentSnapshot(
            state={SecondaryStat.HEALTH: 100},
            active_effects=active_effects,
        )

        assert snapshot.active_effects is active_effects