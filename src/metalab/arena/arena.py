
from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.actions.plans.attack import ATTACK, CAUTION_ATTACK, MINDLESS_ATTACK
from metalab.agent import Agent
from metalab.battle.battle_engine import BattleEngine
from metalab.battle_policies.random_battle_policy import RandomBattlePolicy
from metalab.battle_rules import BattleRules
from metalab.battle_settings import BattleSettings
from metalab.build.build_calculator import BuildCalculator
from metalab.build.const import STAT_DEPENDENCIES
from metalab.build_policies.random_build_policy import RandomBuildPolicy
from metalab.battle_history_formatter import BattleHistoryFormatter


# Зависимости первичных характеристик от вторичных.


# Создаём калькулятор и политики формирования сборок.
build_calculator = BuildCalculator(STAT_DEPENDENCIES)

build_policy_a = RandomBuildPolicy(total_points=10)
build_policy_b = RandomBuildPolicy(total_points=10)

# Формируем сборки участников.
primary_build_a = build_policy_a.create_build()
primary_build_b = build_policy_b.create_build()

secondary_build_a = build_calculator.calculate(primary_build_a)
secondary_build_b = build_calculator.calculate(primary_build_b)

# Создаём агентов.
agent_a = Agent(secondary_build_a)
agent_b = Agent(secondary_build_b)

# Создаём боевые политики.
plans = (ATTACK, CAUTION_ATTACK, MINDLESS_ATTACK)

battle_policy_a = RandomBattlePolicy(plans)
battle_policy_b = RandomBattlePolicy(plans)

# Настраиваем правила боя.
battle_settings = BattleSettings(max_rounds=100)
battle_rules = BattleRules(battle_settings)

# Создаём правила действий.
action_rules = ActionRulesRegistry()

# Запускаем бой.
battle_engine = BattleEngine(
    action_rules=action_rules,
    battle_rules=battle_rules,
)

result = battle_engine.start_battle(
    agent_a=agent_a,
    agent_b=agent_b,
    policy_a=battle_policy_a,
    policy_b=battle_policy_b,
)


formatter = BattleHistoryFormatter()
print(formatter.format(result, primary_build_a, primary_build_b))