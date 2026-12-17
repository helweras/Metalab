from metalab.agent import Agent
from metalab.effects.effect import Effect, InstantEffect, PersistentEffect, PeriodicEffect
from metalab.effects.active_effect import ActiveEffect


class EffectResolver:
    """Управляет применением и жизненным циклом эффектов агентов.

    Применяет мгновенные и постоянные эффекты, регистрирует длительные,
    обрабатывает периодические эффекты и завершает эффекты
    с истёкшей длительностью.
    """

    def apply_effect(
            self,
            effect: Effect,
            target: Agent,
    ) -> None:
        action_result = effect.action_result
        if isinstance(effect, InstantEffect):
            target.apply_action_result(action_result)
        elif isinstance(effect, (PersistentEffect, PeriodicEffect)):
            active_effect = ActiveEffect(
                effect=effect,
                remaining_duration=effect.duration,
            )
            target.add_effect(active_effect)

            if isinstance(effect, PersistentEffect):
                target.apply_action_result(action_result)

    def process_active_effects(
            self,
            agent: Agent,
    ) -> None:
        for active_effect in agent.active_effects:
            if isinstance(active_effect.effect, PeriodicEffect):
                agent.apply_action_result(
                    active_effect.effect.action_result
                )

    def finish_round(self, agent: Agent) -> None:
        for active_effect in agent.active_effects:
            active_effect.decrease_duration()

            if active_effect.is_expired:
                if isinstance(active_effect.effect, PersistentEffect):
                    agent.apply_action_result(
                        active_effect.effect.create_reversal_result()
                    )

                agent.remove_effect(active_effect)
