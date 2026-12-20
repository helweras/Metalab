
from metalab.agent_snapshot import AgentSnapshot
from metalab.battle_result import BattleResult
from metalab.build.primary_build import PrimaryBuild
from metalab.build.stats import PrimaryStat
from metalab.effects.effect import Effect
from metalab.round_record import RoundRecord
from metalab.priority_record import PriorityRecord
from metalab.tournament_participant import TournamentParticipant

class BattleHistoryFormatter:
    """Форматирует результат и историю боя в текстовый вид."""

    def format(
        self,
        result: BattleResult,
        participant_a: TournamentParticipant,
        participant_b: TournamentParticipant,
    ) -> str:
        """Форматирует результат, участников и всю историю боя."""

        if not isinstance(result, BattleResult):
            raise TypeError("result должен иметь тип BattleResult")

        if not isinstance(participant_a, TournamentParticipant):
            raise TypeError(
                "participant_a должен быть TournamentParticipant"
            )

        if not isinstance(participant_b, TournamentParticipant):
            raise TypeError(
                "participant_b должен быть TournamentParticipant"
            )

        agent_a = f"Агент А — {participant_a.name}"
        agent_b = f"Агент Б — {participant_b.name}"

        lines = [
            "========== РЕЗУЛЬТАТ БОЯ ==========",
            f"Исход: {result.outcome.name}",
            f"Раундов проведено: {result.rounds_played}",
            "",
            "УЧАСТНИКИ БОЯ",
            f"  {agent_a} ({participant_a.model_name})",
            f"  {agent_b} ({participant_b.model_name})",
            "",
            "ОСНОВНЫЕ ХАРАКТЕРИСТИКИ",
            f"  {agent_a}: "
            f"{self._format_primary_build(participant_a.primary_build)}",
            f"  {agent_b}: "
            f"{self._format_primary_build(participant_b.primary_build)}",
            "",
            "ФИНАЛЬНОЕ СОСТОЯНИЕ АГЕНТОВ",
            f"  {agent_a}: {self._format_snapshot(result.agent_a_state)}",
            f"  {agent_b}: {self._format_snapshot(result.agent_b_state)}",
            "",
            "========== ИСТОРИЯ БОЯ ==========",
            "",
        ]

        if not result.history.rounds:
            lines.append("История боя пуста.")
            return "\n".join(lines)

        for record in result.history.rounds:
            lines.extend(
                self._format_round(
                    record,
                    participant_a,
                    participant_b,
                )
            )

        lines.append("=================================")

        return "\n".join(lines)

    def _format_round(
        self,
        record: RoundRecord,
        participant_a: TournamentParticipant,
        participant_b: TournamentParticipant,
    ) -> list[str]:
        """Форматирует запись одного раунда."""

        if not isinstance(record, RoundRecord):
            raise TypeError("record должен иметь тип RoundRecord")

        agent_a = f"Агент А — {participant_a.name}"
        agent_b = f"Агент Б — {participant_b.name}"

        lines = [
            f"========== РАУНД {record.round_number} ==========",
            "",
            "СОСТОЯНИЕ В НАЧАЛЕ РАУНДА",
            f"  {agent_a}: {self._format_snapshot(record.agent_a_before)}",
            f"  {agent_b}: {self._format_snapshot(record.agent_b_before)}",
            "",
            f"ПЛАН {agent_a} ---- {record.plan_a.name}",
        ]

        for step in record.plan_a.planned_actions:
            lines.append(
                f"  {step.priority.name}: "
                f"{step.action.action_type.name} "
                f"-> {step.action.target.name}"
            )

        lines.extend(["", f"ПЛАН {agent_b} ---- {record.plan_b.name}"])

        for step in record.plan_b.planned_actions:
            lines.append(
                f"  {step.priority.name}: "
                f"{step.action.action_type.name} "
                f"-> {step.action.target.name}"
            )

        for priority_record in record.priority_records:
            lines.extend(
                self._format_priority(
                    priority_record,
                    participant_a,
                    participant_b,
                )
            )

        lines.extend(
            [
                "",
                "СОСТОЯНИЕ ПОСЛЕ РАУНДА",
                f"  {agent_a}: {self._format_snapshot(record.agent_a_after)}",
                f"  {agent_b}: {self._format_snapshot(record.agent_b_after)}",
                "",
            ]
        )

        return lines

    def _format_priority(
        self,
        record: PriorityRecord,
        participant_a: TournamentParticipant,
        participant_b: TournamentParticipant,
    ) -> list[str]:
        """Форматирует результаты выполнения одного приоритета."""

        return [
            "",
            f"--- ПРИОРИТЕТ {record.priority.name} ---",
            f"  Эффекты агента А — {participant_a.name}:",
            f"    {self._format_effects(record.effects_a)}",
            f"  Эффекты агента Б — {participant_b.name}:",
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
