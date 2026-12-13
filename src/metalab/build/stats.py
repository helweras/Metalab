
from enum import Enum, auto


class PrimaryStat(Enum):
    AGILITY = auto()    # Ловкость
    STRENGTH = auto()   # Сила
    ENDURANCE = auto()  # Выносливость


class SecondaryStat(Enum):
    ARMOR = auto()       # Броня
    ACCURACY = auto()    # Точность
    PERCEPTION = auto()  # Внимательность
    DAMAGE = auto()      # Урон
    ATHLETICISM = auto() # Атлетичность
    HEALTH = auto()          # Здоровье (очки здоровья)
