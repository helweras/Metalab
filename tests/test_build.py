

import pytest

from typing import MutableMapping, cast

from metalab.attribute import Attribute
from metalab.build import Build


class TestBuild:
    @pytest.mark.parametrize(
        "damage, health",
        [
            (6, 4),
            (6, 6),
        ],
    )
    def test_build_with_valid_values(self, damage: int, health: int):
        build = Build({
            Attribute.HEALTH: health,
            Attribute.DAMAGE: damage,
        })

        assert build.attributes[Attribute.DAMAGE] == damage
        assert build.attributes[Attribute.HEALTH] == health

    @pytest.mark.parametrize(
        "damage, health",
        [
            (3.5, 8),
            (7, "4"),
            (True, 10),
        ],
    )
    def test_build_rejects_invalid_types(self, damage, health):
        with pytest.raises(TypeError):
            Build({
                Attribute.HEALTH: health,
                Attribute.DAMAGE: damage,
            })

    def test_build_immutable(self):
        build = Build({
            Attribute.HEALTH: 1,
            Attribute.DAMAGE: 10,
        })

        attributes = cast(
            MutableMapping[Attribute, int],
            build.attributes,
        )

        with pytest.raises(TypeError):
            attributes[Attribute.HEALTH] = 10
