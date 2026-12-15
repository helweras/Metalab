from metalab.action_result import ActionResult
from metalab.actions.action_rules.base import ActionRules
from metalab.agent_perspective import AgentPerspective
from metalab.build.stats import SecondaryStat
from metalab.effects.effect import Effect
from metalab.target import Target


class HighAttackRules(ActionRules):
    def calculate_effects(
            self, state: AgentPerspective, target: Target
    ) -> tuple[Effect, ...]:
        own_state = state.own_state.state
        enemy_state = state.enemy_state.state

        own_damage = own_state[SecondaryStat.DAMAGE]
        own_accuracy = own_state[SecondaryStat.ACCURACY]
        own_athleticism = own_state[SecondaryStat.ATHLETICISM]

        enemy_armor = enemy_state[SecondaryStat.ARMOR]

        delta = enemy_armor - (own_damage + own_accuracy + own_athleticism)

        action_result = ActionResult(SecondaryStat.HEALTH, delta)

        return (Effect(action_result, target),)
