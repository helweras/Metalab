
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

from metalab.attribute import Attribute
from metalab.const.attribute_const import ATTRIBUTE_MIN_VALUES
from metalab.const.build_const import MAX_BUILD_POINTS


@dataclass(frozen=True)
class Build:
    attributes: Mapping[Attribute, int]

    def __post_init__(self) -> None:
        attributes = dict(self.attributes)

        if set(attributes) != set(Attribute):
            raise ValueError("Набор атрибутов билда некорректен")

        if any(type(value) is not int for value in attributes.values()):
            raise TypeError("Значения атрибутов должны быть целыми числами")

        for attribute, min_value in ATTRIBUTE_MIN_VALUES.items():
            if attributes[attribute] < min_value:
                raise ValueError(
                    f"Значение атрибута {attribute.name} "
                    f"не может быть меньше {min_value}"
                )

        if sum(attributes.values()) > MAX_BUILD_POINTS:
            raise ValueError("Билд превышает максимальное количество очков")

        object.__setattr__(
            self,
            "attributes",
            MappingProxyType(attributes),
        )
