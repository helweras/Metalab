from dataclasses import FrozenInstanceError

import pytest

from metalab.action_result import ActionResult
from metalab.build.stats import SecondaryStat


class TestActionResult:
    def test_init(self):
        result = ActionResult(SecondaryStat.HEALTH, 10)

        assert result.attribute == SecondaryStat.HEALTH
        assert result.value == 10

    @pytest.mark.parametrize(
        "attribute, value",
        [
            ("HEALTH", 10),
            (SecondaryStat.HEALTH, "10"),
            (SecondaryStat.HEALTH, 5.7),
            (SecondaryStat.HEALTH, True),
        ],
    )
    def test_init_invalid_types(self, attribute, value):
        with pytest.raises(TypeError):
            ActionResult(attribute, value)

    def test_immutable(self):
        result = ActionResult(SecondaryStat.HEALTH, 10)

        with pytest.raises(FrozenInstanceError):
            result.attribute = SecondaryStat.HEALTH

        with pytest.raises(FrozenInstanceError):
            result.value = 20
