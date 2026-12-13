from metalab.action_result import ActionResult
from metalab.agent_snapshot import AgentSnapshot
from metalab.build.secondary_build import SecondaryBuild
from metalab.build.stats import SecondaryStat


class Agent:
    def __init__(self, build: SecondaryBuild) -> None:
        if not isinstance(build, SecondaryBuild):
            raise TypeError("build must be a SecondaryBuild")

        if SecondaryStat.HEALTH not in build.stats:
            raise ValueError("build must contain HEALTH")

        self.build = build
        self.__current_attributes = dict(build.stats)

    @property
    def is_alive(self) -> bool:
        return self.__current_attributes[SecondaryStat.HEALTH] > 0

    @property
    def snapshot(self) -> AgentSnapshot:
        return AgentSnapshot(self.__current_attributes)


    def apply_action_result(self, action_result: ActionResult) -> None:
        if not isinstance(action_result, ActionResult):
            raise TypeError("action_result must be an ActionResult")

        attribute = action_result.attribute

        if attribute not in self.__current_attributes:
            raise ValueError("attribute is not present in build")

        current_value = self.__current_attributes[attribute]
        new_value = current_value + action_result.value

        if attribute == SecondaryStat.HEALTH:
            max_health = self.build.stats[SecondaryStat.HEALTH]
            new_value = max(0, min(new_value, max_health))

        self.__current_attributes[attribute] = new_value
