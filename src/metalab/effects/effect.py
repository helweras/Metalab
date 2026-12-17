"""Модели эффектов, создаваемых боевыми действиями.

Effect:
    Базовая модель эффекта, содержащая результат воздействия и его цель.

InstantEffect:
    Мгновенный эффект, применяемый один раз.

PersistentEffect:
    Длительный эффект, который однократно изменяет характеристику
    и сохраняет изменение на протяжении заданного количества раундов.

PeriodicEffect:
    Периодический эффект, который повторно применяется в течение
    заданного количества раундов.
"""

from dataclasses import dataclass

from metalab.action_result import ActionResult
from metalab.target import Target


@dataclass(frozen=True)
class Effect:
    action_result: ActionResult
    target: Target

    def __post_init__(self):
        if not isinstance(self.action_result, ActionResult):
            raise TypeError("action_result must be an ActionResult")

        if not isinstance(self.target, Target):
            raise TypeError("Target must be a Target")

@dataclass(frozen=True)
class InstantEffect(Effect):
    pass


@dataclass(frozen=True)
class PersistentEffect(Effect):
    duration: int

    def create_reversal_result(self) -> ActionResult:
        return ActionResult(
            value=-self.action_result.value,
            attribute=self.action_result.attribute,
        )


@dataclass(frozen=True)
class PeriodicEffect(Effect):
    duration: int