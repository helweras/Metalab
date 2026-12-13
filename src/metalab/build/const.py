
from metalab.build.stat_dependency import StatDependency
from metalab.build.stats import PrimaryStat, SecondaryStat


STAT_DEPENDENCIES = (
    StatDependency(PrimaryStat.AGILITY, SecondaryStat.ARMOR, 2),
    StatDependency(PrimaryStat.AGILITY, SecondaryStat.PERCEPTION, 1),
    StatDependency(PrimaryStat.AGILITY, SecondaryStat.ACCURACY, 1),

    StatDependency(PrimaryStat.STRENGTH, SecondaryStat.DAMAGE, 2),
    StatDependency(PrimaryStat.STRENGTH, SecondaryStat.ATHLETICISM, 1),
    StatDependency(PrimaryStat.STRENGTH, SecondaryStat.ACCURACY, 1),

    StatDependency(PrimaryStat.ENDURANCE, SecondaryStat.HEALTH, 2, 10),
    StatDependency(PrimaryStat.ENDURANCE, SecondaryStat.ATHLETICISM, 1),
    StatDependency(PrimaryStat.ENDURANCE, SecondaryStat.PERCEPTION, 1),
)
