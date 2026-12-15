from dataclasses import FrozenInstanceError
from types import MappingProxyType

import pytest

from metalab.agent_snapshot import AgentSnapshot
from metalab.build.stats import SecondaryStat


class TestAgentSnapshot:
    def test_init(self):
        state = {SecondaryStat.HEALTH: 100}

        snapshot = AgentSnapshot(state)

        assert snapshot.state == state

    def test_state_is_mapping_proxy(self):
        snapshot = AgentSnapshot({SecondaryStat.HEALTH: 100})

        assert isinstance(snapshot.state, MappingProxyType)

    def test_state_are_immutable(self):
        snapshot = AgentSnapshot({SecondaryStat.HEALTH: 100})

        with pytest.raises(TypeError):
            snapshot.state[SecondaryStat.HEALTH] = 50

    def test_source_mapping_changes_do_not_affect_snapshot(self):
        state = {SecondaryStat.HEALTH: 100}

        snapshot = AgentSnapshot(state)
        state[SecondaryStat.HEALTH] = 50

        assert snapshot.state[SecondaryStat.HEALTH] == 100

    def test_init_copies_source_mapping(self):
        state = {SecondaryStat.HEALTH: 100}

        snapshot = AgentSnapshot(state)

        assert snapshot.state is not state

    def test_immutable(self):
        snapshot = AgentSnapshot({SecondaryStat.HEALTH: 100})

        with pytest.raises(FrozenInstanceError):
            snapshot.state = {SecondaryStat.HEALTH: 50}
