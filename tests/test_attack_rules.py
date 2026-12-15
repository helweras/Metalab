import pytest

from metalab.action_result import ActionResult
from metalab.actions.action_rules.attack_rules.attack import AttackRules
from metalab.agent_perspective import AgentPerspective
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.stats import SecondaryStat
from metalab.effects.effect import Effect
from metalab.target import Target


class TestAttackRules:
    """Тесты класса AttackRules."""

    @pytest.mark.parametrize(
        "damage, target",
        [
            (1, Target.ENEMY),
            (2, Target.ENEMY),
            (5, Target.ENEMY),
            (10, Target.SELF),
        ],
    )
    def test_calculate_effects(self, damage, target):
        """Проверяет расчёт эффекта атаки."""
        state = AgentPerspective(
            own_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                    SecondaryStat.DAMAGE: damage,
                }
            ),
            enemy_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                    SecondaryStat.DAMAGE: 3,
                }
            ),
        )

        rules = AttackRules()
        effects = rules.calculate_effects(state, target)

        assert isinstance(effects, tuple)
        assert len(effects) == 1

        effect = effects[0]

        assert isinstance(effect, Effect)
        assert effect.action_result == ActionResult(
            SecondaryStat.HEALTH,
            -damage,
        )
        assert effect.target is target

    def test_calculate_effects_with_zero_damage(self):
        """Проверяет расчёт атаки с нулевым уроном."""
        state = AgentPerspective(
            own_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                    SecondaryStat.DAMAGE: 0,
                }
            ),
            enemy_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                    SecondaryStat.DAMAGE: 3,
                }
            ),
        )

        effects = AttackRules().calculate_effects(state, Target.ENEMY)

        assert effects[0].action_result == ActionResult(
            SecondaryStat.HEALTH,
            0,
        )

    def test_calculate_effects_without_damage(self):
        """Проверяет ошибку при отсутствии характеристики урона."""
        state = AgentPerspective(
            own_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                }
            ),
            enemy_state=AgentSnapshot(
                {
                    SecondaryStat.HEALTH: 100,
                    SecondaryStat.DAMAGE: 3,
                }
            ),
        )

        with pytest.raises(KeyError):
            AttackRules().calculate_effects(state, Target.ENEMY)
