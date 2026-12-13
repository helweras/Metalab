import pytest

from metalab.action_result import ActionResult
from metalab.agent import Agent
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat


@pytest.fixture
def build():
    """Создаёт тестовый билд."""
    return SecondaryBuild(
        {
            SecondaryStat.HEALTH: 100,
            SecondaryStat.ARMOR: 20,
            SecondaryStat.DAMAGE: 15,
        }
    )


@pytest.fixture
def agent(build):
    """Создаёт тестового участника."""
    return Agent(build)


class TestAgent:
    """Тесты участника."""

    def test_init(self, build):
        """Проверяет инициализацию."""
        agent = Agent(build)

        assert agent.build is build
        assert agent.is_alive

    def test_init_invalid_build(self):
        """Проверяет недопустимый билд."""
        with pytest.raises(TypeError):
            Agent({})

    def test_init_without_health(self):
        """Проверяет билд без здоровья."""
        build = SecondaryBuild(
            {
                SecondaryStat.ARMOR: 20,
            }
        )

        with pytest.raises(ValueError):
            Agent(build)

    def test_is_alive(self, agent):
        """Проверяет состояние участника."""
        assert agent.is_alive

    @pytest.mark.parametrize(
        "health, expected",
        [
            (0, False),
            (1, True),
            (100, True),
        ],
    )
    def test_is_alive_by_health(self, health, expected):
        """Проверяет состояние при разном здоровье."""
        build = SecondaryBuild(
            {
                SecondaryStat.HEALTH: health,
            }
        )
        agent = Agent(build)

        assert agent.is_alive is expected

    def test_snapshot(self, agent):
        """Проверяет создание снимка."""
        snapshot = agent.snapshot

        assert isinstance(snapshot, AgentSnapshot)

    def test_apply_action_result(self, agent):
        """Проверяет изменение характеристики."""
        result = ActionResult(
            attribute=SecondaryStat.ARMOR,
            value=-5,
        )

        agent.apply_action_result(result)

        assert agent.snapshot.attributes[SecondaryStat.ARMOR] == 15

    def test_apply_action_result_increases_health(self, agent):
        """Проверяет восстановление здоровья."""
        result = ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=20,
        )

        agent.apply_action_result(result)

        assert agent.snapshot.attributes[SecondaryStat.HEALTH] == 100

    def test_apply_action_result_decreases_health(self, agent):
        """Проверяет уменьшение здоровья."""
        result = ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=-30,
        )

        agent.apply_action_result(result)

        assert agent.snapshot.attributes[SecondaryStat.HEALTH] == 70

    def test_health_cannot_exceed_maximum(self, agent):
        """Проверяет верхнюю границу здоровья."""
        result = ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=50,
        )

        agent.apply_action_result(result)

        assert agent.snapshot.attributes[SecondaryStat.HEALTH] == 100

    def test_health_cannot_be_negative(self, agent):
        """Проверяет нижнюю границу здоровья."""
        result = ActionResult(
            attribute=SecondaryStat.HEALTH,
            value=-150,
        )

        agent.apply_action_result(result)

        assert agent.snapshot.attributes[SecondaryStat.HEALTH] == 0
        assert not agent.is_alive

    def test_apply_invalid_action_result(self, agent):
        """Проверяет недопустимый результат действия."""
        with pytest.raises(TypeError):
            agent.apply_action_result("invalid")

    def test_apply_missing_attribute(self, agent):
        """Проверяет характеристику, отсутствующую в билде."""
        result = ActionResult(
            attribute=SecondaryStat.ACCURACY,
            value=10,
        )

        with pytest.raises(ValueError):
            agent.apply_action_result(result)
