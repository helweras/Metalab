from metalab.agent import Agent
from metalab.attribute import Attribute
from metalab.battle_engine import BattleEngine
from metalab.build import Build
from metalab.actions.action_rules_registry import ActionRulesRegistry
from metalab.battle_rules import BattleRules
from metalab.battle_settings import BattleSettings
from metalab.battle_policies.battle_policy import BattlePolicy
from metalab.actions.plans import AVAILABLE_PLANS
from metalab.battle_history_formatter import BattleHistoryFormatter

build_a = Build(
    {
        Attribute.DAMAGE: 5,
        Attribute.HEALTH: 6
    }
)

build_b = Build(
    {
        Attribute.DAMAGE: 7,
        Attribute.HEALTH: 4
    }
)

agent_a = Agent(build_a)
agent_b = Agent(build_b)


strategy_a = BattlePolicy(AVAILABLE_PLANS)
strategy_b = BattlePolicy(AVAILABLE_PLANS)


engine = BattleEngine(
    action_rules=ActionRulesRegistry(),
    battle_rules=BattleRules(BattleSettings(max_rounds=10))
)

result = engine.start_battle(
    agent_a=agent_a,
    agent_b=agent_b,
    strategy_a=strategy_a,
    strategy_b=strategy_b,
)

formatter = BattleHistoryFormatter()
print(formatter.format(result))