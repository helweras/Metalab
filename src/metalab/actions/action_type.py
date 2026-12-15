from enum import Enum, auto


class ActionType(Enum):
    ATTACK = auto()
    LOW_ATTACK = auto()
    SELF_DAMAGE = auto()
    DOWN_ARMOR = auto()
    HIGH_ATTACK = auto()
    UP_ARMOR = auto()

