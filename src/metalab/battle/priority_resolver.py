from metalab.actions.action_priority import ActionPriority
from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep
from metalab.agent import Agent
from metalab.agent_perspective import AgentPerspective
from metalab.effects.effect import Effect
from metalab.priority_record import PriorityRecord
from metalab.target import Target


class PriorityResolver:
    """Рассчитывает и применяет действия одного приоритета."""

    def __init__(self, action_rules: ActionRulesRegistry) -> None:
        if not isinstance(action_rules, ActionRulesRegistry):
            raise TypeError("action_rules must be an ActionRulesRegistry")

        self.__action_rules = action_rules

    def __calculate_effects(
        self,
        plan_steps: tuple[PlanStep, ...],
        perspective: AgentPerspective,
    ) -> tuple[Effect, ...]:
        effects: list[Effect] = []

        for step in plan_steps:
            action = step.action
            rules = self.__action_rules.get(action.action_type)

            action_effects = rules.calculate_effects(
                state=perspective,
                target=action.target,
            )

            effects.extend(action_effects)

        return tuple(effects)

    @staticmethod
    def __apply_effects(
        source_agent: Agent,
        target_agent: Agent,
        effects: tuple[Effect, ...],
    ) -> None:
        for effect in effects:
            if effect.target == Target.SELF:
                recipient = source_agent
            elif effect.target == Target.ENEMY:
                recipient = target_agent
            else:
                raise ValueError("Unknown effect target")

            recipient.apply_action_result(effect.action_result)

    def resolve(
        self,
        priority: ActionPriority,
        plan_a: Plan,
        plan_b: Plan,
        agent_a: Agent,
        agent_b: Agent,
        perspective_a: AgentPerspective,
        perspective_b: AgentPerspective,
    ) -> PriorityRecord:
        """Выполняет действия обоих участников одного приоритета."""

        steps_a = plan_a.get_actions_by_priority(priority)
        steps_b = plan_b.get_actions_by_priority(priority)

        # Рассчитываем эффекты на одном состоянии.
        effects_a = self.__calculate_effects(steps_a, perspective_a)
        effects_b = self.__calculate_effects(steps_b, perspective_b)

        # Только после расчёта обоих участников применяем эффекты.
        self.__apply_effects(agent_a, agent_b, effects_a)
        self.__apply_effects(agent_b, agent_a, effects_b)

        return PriorityRecord(
            priority=priority,
            effects_a=effects_a,
            effects_b=effects_b,
        )
