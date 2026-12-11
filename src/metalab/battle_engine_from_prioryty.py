from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.actions.plan_step import PlanStep
from metalab.agent import Agent
from metalab.agent_perspective import AgentPerspective
from metalab.agent_strategy import AgentStrategy
from metalab.battle_history import BattleHistory
from metalab.battle_result import BattleResult
from metalab.battle_rules import BattleRules
from metalab.effect import Effect
from metalab.round_record import RoundRecord, PriorityRecord
from metalab.target import Target


class BattleEngine:
    def __init__(
            self,
            action_rules: ActionRulesRegistry,
            battle_rules: BattleRules,
    ) -> None:
        if not isinstance(action_rules, ActionRulesRegistry):
            raise TypeError("action_rules must be an ActionRulesRegistry")

        if not isinstance(battle_rules, BattleRules):
            raise TypeError("battle_rules must be a BattleRules")

        self.__action_rules = action_rules
        self.__battle_rules = battle_rules
        # Правила исполнения действий и определения исхода боя.
        # Не зависят от конкретных участников и могут использоваться
        # при проведении нескольких боёв.


    def apply_effects(
            self,
            source_agent: Agent,
            target_agent: Agent,
            effects: tuple[Effect, ...],
    ) -> None:
        if not isinstance(source_agent, Agent):
            raise TypeError("source_agent must be an Agent")

        if not isinstance(target_agent, Agent):
            raise TypeError("target_agent must be an Agent")

        if not isinstance(effects, tuple):
            raise TypeError("effects must be a tuple")

        if not all(isinstance(effect, Effect) for effect in effects):
            raise TypeError("all effects must be Effect instances")

        for effect in effects:
            if effect.target == Target.SELF:
                recipient = source_agent
            elif effect.target == Target.ENEMY:
                recipient = target_agent
            else:
                raise ValueError("Unknown effect target")

            recipient.apply_action_result(effect.action_result)

    def calculate_effects_priorities(
            self,
            plan_steps: tuple[PlanStep, ...],
            source_perspective: AgentPerspective,
    ) -> tuple[Effect, ...]:

        effects: list[Effect] = []

        for step in plan_steps:
            action = step.action
            action_rules = self.__action_rules.get(action.action_type)

            action_effects = action_rules.calculate_effects(
                state=source_perspective,
                target=action.target,
            )

            effects.extend(action_effects)

        return tuple(effects)

    def conduct_priority_of_actions(
            self,
            priority: ActionPriority,
            plan_a: Plan,
            plan_b: Plan,
            agent_a: Agent,
            agent_b: Agent,
            a_perspective: AgentPerspective,
            b_perspective: AgentPerspective,
            priority_records: list[PriorityRecord],
    ) -> None:

        plan_actions_a = plan_a.get_actions_by_priority(priority)
        plan_actions_b = plan_b.get_actions_by_priority(priority)

        effects_a = self.calculate_effects_priorities(
            plan_steps=plan_actions_a,
            source_perspective=a_perspective,
        )

        effects_b = self.calculate_effects_priorities(
            plan_steps=plan_actions_b,
            source_perspective=b_perspective,
        )

        self.apply_effects(agent_a, agent_b, effects_a)
        self.apply_effects(agent_b, agent_a, effects_b)

        priority_records.append(
            PriorityRecord(
                priority=priority,
                effects_a=effects_a,
                effects_b=effects_b,
            )
        )

    def start_battle(
            self,
            agent_a: Agent,
            agent_b: Agent,
            strategy_a: AgentStrategy,
            strategy_b: AgentStrategy,
    ) -> BattleResult:

        if not isinstance(agent_a, Agent):
            raise TypeError("agent_a must be an Agent")

        if not isinstance(agent_b, Agent):
            raise TypeError("agent_b must be an Agent")

        if not isinstance(strategy_a, AgentStrategy):
            raise TypeError("strategy_a must be an AgentStrategy")

        if not isinstance(strategy_b, AgentStrategy):
            raise TypeError("strategy_b must be an AgentStrategy")

        if agent_a is agent_b:
            raise ValueError("An agent cannot fight itself")

        round_records: list[RoundRecord] = []
        # Счётчик начинается с нуля и увеличивается после каждого раунда.
        current_round = 0

        # Проверяем начальное состояние участников.
        alive_a = agent_a.is_alive
        alive_b = agent_b.is_alive

        outcome = self.__battle_rules.determine_outcome(
            agent_a_alive=alive_a,
            agent_b_alive=alive_b,
            current_round=current_round,
        )

        # Раунды выполняются, пока правила боя не определят его исход.
        while outcome is None:
            priority_record: list[PriorityRecord] = []

            snapshot_a_start = agent_a.snapshot
            snapshot_b_start = agent_b.snapshot

            snapshot_a = snapshot_a_start
            snapshot_b = snapshot_b_start

            # Формируем перспективы участников:
            # каждый агент видит собственное состояние и состояние противника.
            a_perspective = AgentPerspective(
                own_state=snapshot_a,
                enemy_state=snapshot_b
            )
            b_perspective = AgentPerspective(
                own_state=snapshot_b,
                enemy_state=snapshot_a
            )

            plan_a = strategy_a.choose_plan(a_perspective)
            plan_b = strategy_b.choose_plan(b_perspective)
            # HIGH PRIORITY
            self.conduct_priority_of_actions(priority=ActionPriority.HIGH,
                                             plan_a=plan_a,
                                             plan_b=plan_b,
                                             agent_a=agent_a,
                                             agent_b=agent_b,
                                             a_perspective=a_perspective,
                                             b_perspective=b_perspective,
                                             priority_records=priority_record)

            snapshot_a = agent_a.snapshot
            snapshot_b = agent_b.snapshot

            a_perspective = AgentPerspective(
                own_state=snapshot_a,
                enemy_state=snapshot_b
            )
            b_perspective = AgentPerspective(
                own_state=snapshot_b,
                enemy_state=snapshot_a
            )
            # MEDIUM PRIORITY
            self.conduct_priority_of_actions(priority=ActionPriority.MEDIUM,
                                             plan_a=plan_a,
                                             plan_b=plan_b,
                                             agent_a=agent_a,
                                             agent_b=agent_b,
                                             a_perspective=a_perspective,
                                             b_perspective=b_perspective,
                                             priority_records=priority_record)

            snapshot_a = agent_a.snapshot
            snapshot_b = agent_b.snapshot

            a_perspective = AgentPerspective(
                own_state=snapshot_a,
                enemy_state=snapshot_b
            )
            b_perspective = AgentPerspective(
                own_state=snapshot_b,
                enemy_state=snapshot_a
            )

            # LOW PRIORITY
            self.conduct_priority_of_actions(priority=ActionPriority.LOW,
                                             plan_a=plan_a,
                                             plan_b=plan_b,
                                             agent_a=agent_a,
                                             agent_b=agent_b,
                                             a_perspective=a_perspective,
                                             b_perspective=b_perspective,
                                             priority_records=priority_record)

            current_round += 1

            # Сохраняем состояние обоих участников после завершения раунда.
            snapshot_a_after = agent_a.snapshot
            snapshot_b_after = agent_b.snapshot

            outcome = self.__battle_rules.determine_outcome(
                agent_a_alive=agent_a.is_alive,
                agent_b_alive=agent_b.is_alive,
                current_round=current_round,
            )

            round_records.append(RoundRecord(
                round_number=current_round,
                agent_a_before=snapshot_a_start,
                agent_b_before=snapshot_b_start,
                plan_a=plan_a,
                plan_b=plan_b,
                priority_records=tuple(priority_record),
                agent_a_after=snapshot_a_after,
                agent_b_after=snapshot_b_after,
            ))

        # Возвращаем результат боя с итоговым состоянием обоих участников.
        return BattleResult(
            outcome=outcome,
            rounds_played=current_round,
            agent_a_state=agent_a.snapshot,
            agent_b_state=agent_b.snapshot,
            history=BattleHistory(rounds=tuple(round_records))
        )
