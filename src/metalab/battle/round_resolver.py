from metalab.actions.action_priority import ActionPriority
from metalab.actions.plan import Plan
from metalab.agent import Agent
from metalab.agent_perspective import AgentPerspective
from metalab.battle.priority_resolver import PriorityResolver
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.round_record import RoundRecord
from metalab.priority_record import PriorityRecord
from metalab.battle.effect_resolver import EffectResolver


class RoundResolver:
    """Управляет выполнением одного раунда."""

    PRIORITY_ORDER = (
        ActionPriority.HIGH,
        ActionPriority.MEDIUM,
        ActionPriority.LOW,
    )

    def __init__(self, priority_resolver: PriorityResolver, effect_resolver: EffectResolver) -> None:
        if not isinstance(priority_resolver, PriorityResolver):
            raise TypeError("priority_resolver must be a PriorityResolver")

        self.__priority_resolver = priority_resolver
        self.__effect_resolver = effect_resolver

    def resolve(
        self,
        round_number: int,
        agent_a: Agent,
        agent_b: Agent,
        policy_a: BattlePolicy,
        policy_b: BattlePolicy,
    ) -> RoundRecord:
        """Выбирает планы и выполняет все приоритеты раунда."""

        # Сохраняем начальное состояние обоих участников.
        snapshot_a_start = agent_a.snapshot
        snapshot_b_start = agent_b.snapshot

        # Формируем представления состояния для каждой политики.
        perspective_a = AgentPerspective(
            own_state=snapshot_a_start,
            enemy_state=snapshot_b_start,
        )
        perspective_b = AgentPerspective(
            own_state=snapshot_b_start,
            enemy_state=snapshot_a_start,
        )

        # Получаем планы действий обоих участников на текущий раунд.
        plan_a: Plan = policy_a.choose_plan(perspective_a)
        plan_b: Plan = policy_b.choose_plan(perspective_b)

        priority_records: list[PriorityRecord] = []

        # Применяем периодические эффекты, действующие с начала раунда.
        self.__effect_resolver.process_active_effects(agent_a)
        self.__effect_resolver.process_active_effects(agent_b)

        # Последовательно выполняем действия по приоритетам.
        for priority in self.PRIORITY_ORDER:
            # Создаём снимки состояния после применения предыдущих эффектов.
            snapshot_a = agent_a.snapshot
            snapshot_b = agent_b.snapshot

            # Формируем актуальные представления состояния для обоих участников.
            perspective_a = AgentPerspective(
                own_state=snapshot_a,
                enemy_state=snapshot_b,
            )
            perspective_b = AgentPerspective(
                own_state=snapshot_b,
                enemy_state=snapshot_a,
            )

            # Рассчитываем и применяем действия обоих участников текущего приоритета.
            priority_record = self.__priority_resolver.resolve(
                priority=priority,
                plan_a=plan_a,
                plan_b=plan_b,
                agent_a=agent_a,
                agent_b=agent_b,
                perspective_a=perspective_a,
                perspective_b=perspective_b,
            )

            priority_records.append(priority_record)

        # Уменьшаем длительность активных эффектов и завершаем истёкшие.
        self.__effect_resolver.finish_round(agent_a)
        self.__effect_resolver.finish_round(agent_b)

        # Формируем запись о результатах раунда.
        return RoundRecord(
            round_number=round_number,
            agent_a_before=snapshot_a_start,
            agent_b_before=snapshot_b_start,
            plan_a=plan_a,
            plan_b=plan_b,
            priority_records=tuple(priority_records),
            agent_a_after=agent_a.snapshot,
            agent_b_after=agent_b.snapshot,
        )
