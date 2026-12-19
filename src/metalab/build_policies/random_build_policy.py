import random

from metalab.build.primary_build import PrimaryBuild
from metalab.build.stats import PrimaryStat
from metalab.build_policies.build_policy import BuildPolicy


class RandomBuildPolicy(BuildPolicy):
    """Политика случайного распределения очков характеристик."""

    def __init__(self, total_points: int, name: str) -> None:
        if (
            not isinstance(total_points, int)
            or isinstance(total_points, bool)
            or total_points < 0
        ):
            raise ValueError("total_points должен быть неотрицательным целым")

        self.__total_points = total_points
        self.__name = name

    @property
    def name(self) -> str:
        return self.__name

    def create_build(self) -> PrimaryBuild:
        stats = {stat: 0 for stat in PrimaryStat}

        for _ in range(self.__total_points):
            stat = random.choice(tuple(PrimaryStat))
            stats[stat] += 1

        return PrimaryBuild(stats=stats)