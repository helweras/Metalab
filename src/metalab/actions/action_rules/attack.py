from metalab.action_result import ActionResult
from metalab.actions.action_rules.base import ActionRules
from metalab.agent_perspective import AgentPerspective
from metalab.build.stats import SecondaryStat
from metalab.effect import Effect
from metalab.target import Target


class AttackRules(ActionRules):
    def calculate_effects(
        self, state: AgentPerspective, target: Target
    ) -> tuple[Effect, ...]:
        own_state = state.own_state.attributes
        own_damage = own_state[SecondaryStat.DAMAGE]

        delta = -own_damage

        action_result = ActionResult(SecondaryStat.HEALTH, delta)

        return (Effect(action_result, target),)
