from metalab.agent_snapshot import AgentSnapshot
from metalab.battle_result import BattleResult
from metalab.build.primary_build import PrimaryBuild
from metalab.build.stats import PrimaryStat
from metalab.effects.effect import Effect
from metalab.round_record import PriorityRecord, RoundRecord


class BattleHistoryFormatter:
    """Форматирует результат и историю боя в текстовый вид."""

    def format(
        self,
        result: BattleResult,
        agent_a_build: PrimaryBuild,
        agent_b_build: PrimaryBuild,
    ) -> str:
        """Форматирует результат, билды и всю историю боя."""

        if not isinstance(result, BattleResult):
            raise TypeError("result должен иметь тип BattleResult")

        lines = [
            "========== РЕЗУЛЬТАТ БОЯ ==========",
            f"Исход: {result.outcome.name}",
            f"Раундов проведено: {result.rounds_played}",
            "",
            "ОСНОВНЫЕ ХАРАКТЕРИСТИКИ АГЕНТОВ",
            f"  Агент А: {self._format_primary_build(agent_a_build)}",
            f"  Агент Б: {self._format_primary_build(agent_b_build)}",
            "",
            "ФИНАЛЬНОЕ СОСТОЯНИЕ АГЕНТОВ",
            f"  Агент А: {self._format_snapshot(result.agent_a_state)}",
            f"  Агент Б: {self._format_snapshot(result.agent_b_state)}",
            "",
            "========== ИСТОРИЯ БОЯ ==========",
            "",
        ]

        if not result.history.rounds:
            lines.append("История боя пуста.")
            return "\n".join(lines)

        for record in result.history.rounds:
            lines.extend(self._format_round(record))

        lines.append("=================================")

        return "\n".join(lines)

    def _format_round(self, record: RoundRecord) -> list[str]:
        """Форматирует запись одного раунда."""

        if not isinstance(record, RoundRecord):
            raise TypeError("record должен иметь тип RoundRecord")

        lines = [
            f"========== РАУНД {record.round_number} ==========",
            "",
            "СОСТОЯНИЕ В НАЧАЛЕ РАУНДА",
            f"  Агент А: {self._format_snapshot(record.agent_a_before)}",
            f"  Агент Б: {self._format_snapshot(record.agent_b_before)}",
            "",
            f"ПЛАН АГЕНТА А ---- {record.plan_a.name}",
        ]

        for step in record.plan_a.planned_actions:
            lines.append(
                f"  {step.priority.name}: "
                f"{step.action.action_type.name} "
                f"-> {step.action.target.name}"
            )

        lines.extend(["", f"ПЛАН АГЕНТА Б ---- {record.plan_b.name}"])

        for step in record.plan_b.planned_actions:
            lines.append(
                f"  {step.priority.name}: "
                f"{step.action.action_type.name} "
                f"-> {step.action.target.name}"
            )

        for priority_record in record.priority_records:
            lines.extend(self._format_priority(priority_record))

        lines.extend(
            [
                "",
                "СОСТОЯНИЕ ПОСЛЕ РАУНДА",
                f"  Агент А: {self._format_snapshot(record.agent_a_after)}",
                f"  Агент Б: {self._format_snapshot(record.agent_b_after)}",
                "",
            ]
        )

        return lines

    def _format_priority(self, record: PriorityRecord) -> list[str]:
        """Форматирует результаты выполнения одного приоритета."""

        return [
            "",
            f"--- ПРИОРИТЕТ {record.priority.name} ---",
            "  Эффекты агента А:",
            f"    {self._format_effects(record.effects_a)}",
            "  Эффекты агента Б:",
            f"    {self._format_effects(record.effects_b)}",
        ]

    @staticmethod
    def _format_primary_build(build: PrimaryBuild) -> str:
        """Форматирует билд первичных характеристик."""

        if not isinstance(build, PrimaryBuild):
            raise TypeError("build должен иметь тип PrimaryBuild")

        return ", ".join(
            f"{stat.name}={build.stats.get(stat, 0)}"
            for stat in PrimaryStat
        )

    @staticmethod
    def _format_snapshot(snapshot: AgentSnapshot) -> str:
        """Форматирует снимок состояния агента."""

        if not isinstance(snapshot, AgentSnapshot):
            raise TypeError("snapshot должен иметь тип AgentSnapshot")

        return ", ".join(
            f"{attribute.name}={value}"
            for attribute, value in snapshot.state.items()
        )

    @staticmethod
    def _format_effects(effects: tuple[Effect, ...]) -> str:
        """Форматирует список эффектов."""

        if not isinstance(effects, tuple):
            raise TypeError("effects должен быть кортежем")

        if not all(isinstance(effect, Effect) for effect in effects):
            raise TypeError("Все элементы effects должны иметь тип Effect")

        if not effects:
            return "Нет"

        return "; ".join(
            f"{effect.target.name}: "
            f"{effect.action_result.attribute.name} "
            f"{effect.action_result.value:+}"
            for effect in effects
        )