from metalab.action_result import ActionResult
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat
from metalab.effects.active_effect import ActiveEffect
from metalab.effects.active_effect_snapshot import ActiveEffectSnapshot

class Agent:
    def __init__(self, build: SecondaryBuild) -> None:
        if not isinstance(build, SecondaryBuild):
            raise TypeError("build must be a SecondaryBuild")

        if SecondaryStat.HEALTH not in build.stats:
            raise ValueError("build must contain HEALTH")

        self.build = build
        self.__current_attributes = dict(build.stats)
        self.__active_effects: list[ActiveEffect] = []

    @property
    def is_alive(self) -> bool:
        return self.__current_attributes[SecondaryStat.HEALTH] > 0

    @property
    def snapshot(self) -> AgentSnapshot:
        return AgentSnapshot(
            state=self.__current_attributes,
            active_effects=self.get_active_effects_snapshot(),
        )

    @property
    def active_effects(self) -> tuple[ActiveEffect, ...]:
        """Возвращает неизменяемое представление активных эффектов."""
        return tuple(self.__active_effects)

    def add_effect(self, effect: ActiveEffect) -> None:
        if not isinstance(effect, ActiveEffect):
            raise TypeError("effect должен быть ActiveEffect")

        self.__active_effects.append(effect)

    def remove_effect(self, effect: ActiveEffect) -> None:
        """Удаляет длительный эффект."""
        self.__active_effects.remove(effect)

    def get_active_effects_snapshot(
            self,
    ) -> tuple[ActiveEffectSnapshot, ...]:
        return tuple(
            ActiveEffectSnapshot(
                effect=effect.effect,
                remaining_duration=effect.remaining_duration,
            )
            for effect in self.__active_effects
        )

    def apply_action_result(self, action_result: ActionResult) -> None:
        if not isinstance(action_result, ActionResult):
            raise TypeError("action_result must be an ActionResult")

        attribute = action_result.attribute

        if attribute not in self.__current_attributes:
            raise ValueError("attribute is not present in build")

        current_value = self.__current_attributes[attribute]
        new_value = current_value + action_result.value

        if attribute == SecondaryStat.HEALTH:
            max_health = self.build.stats[SecondaryStat.HEALTH]
            if new_value > max_health:
                new_value = max_health

        self.__current_attributes[attribute] = new_value
