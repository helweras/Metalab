from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.actions.plans.attack import ATTACK, CAUTION_ATTACK, MINDLESS_ATTACK
from metalab.agent import Agent
from metalab.battle.battle_engine import BattleEngine
from metalab.battle_history_formatter import BattleHistoryFormatter
from metalab.battle_policies.random_battle_policy import RandomBattlePolicy
from metalab.battle_rules import BattleRules
from metalab.battle_settings import BattleSettings
from metalab.build.build_calculator import BuildCalculator
from metalab.build.const import STAT_DEPENDENCIES
from metalab.build_policies.random_build_policy import RandomBuildPolicy
from metalab.tournament_participant import TournamentParticipant
from metalab.build.stats import PrimaryStat
from metalab.build.primary_build import PrimaryBuild

build_1 = {
    PrimaryStat.AGILITY: 6,
    PrimaryStat.STRENGTH: 2,
    PrimaryStat.ENDURANCE: 2
}

build_2 = {
    PrimaryStat.AGILITY: 3,
    PrimaryStat.STRENGTH: 6,
    PrimaryStat.ENDURANCE: 1
}
primary_build_a = PrimaryBuild(build_1)
primary_build_b = PrimaryBuild(build_2)
# Создаём калькулятор билдов.
build_calculator = BuildCalculator(STAT_DEPENDENCIES)

# Создаём модели формирования билдов.
build_policy_a = RandomBuildPolicy(total_points=10, name="build_1")
build_policy_b = RandomBuildPolicy(total_points=10, name="build_2")

# Формируем билды.
# primary_build_a = build_policy_a.create_build()
# primary_build_b = build_policy_b.create_build()

secondary_build_a = build_calculator.calculate(primary_build_a)
secondary_build_b = build_calculator.calculate(primary_build_b)

# Создаём модели боевых стратегий.
plans = (ATTACK, CAUTION_ATTACK, MINDLESS_ATTACK)

battle_policy_a = RandomBattlePolicy(plans, name="battle_1")
battle_policy_b = RandomBattlePolicy(plans, name="battle_2")

# Создаём участников турнира.
participant_a = TournamentParticipant(
    name="participant_a",
    model_name=f"{build_policy_a.name} + {battle_policy_a.name}",
    primary_build=primary_build_a,
    secondary_build=secondary_build_a,
    agent=Agent(secondary_build_a),
    battle_policy=battle_policy_a,
)

participant_b = TournamentParticipant(
    name="participant_b",
    model_name=f"{build_policy_b.name} + {battle_policy_b.name}",
    primary_build=primary_build_b,
    secondary_build=secondary_build_b,
    agent=Agent(secondary_build_b),
    battle_policy=battle_policy_b,
)

# Настраиваем правила боя.
battle_rules = BattleRules(
    BattleSettings(max_rounds=100)
)

action_rules = ActionRulesRegistry()

# Создаём движок боя.
battle_engine = BattleEngine(
    action_rules=action_rules,
    battle_rules=battle_rules,
)

# Запускаем бой.
result = battle_engine.start_battle(
    participant_a=participant_a,
    participant_b=participant_b,
)

# Форматируем историю боя.
formatter = BattleHistoryFormatter()

print(f"Участник A: {participant_a.name}")
print(f"Модель A: {participant_a.model_name}")
print(f"Участник B: {participant_b.name}")
print(f"Модель B: {participant_b.model_name}")

print(
    formatter.format(
        result,
        participant_a.primary_build,
        participant_b.primary_build,
    )
)
