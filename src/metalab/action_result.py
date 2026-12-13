from dataclasses import dataclass

from metalab.build.stats import SecondaryStat


@dataclass(frozen=True)
class ActionResult:
    attribute: SecondaryStat
    value: int

    def __post_init__(self):
        if not isinstance(self.attribute, SecondaryStat):
            raise TypeError("attribute must be a SecondaryStat")

        if type(self.value) is not int:
            raise TypeError("value must be an int")
