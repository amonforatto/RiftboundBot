from enum import Enum, auto

class Zone(Enum):
    BASE = auto()
    BATTLEFIELD = auto()
    HAND = auto()
    DECK = auto()
    RUNE_DECK = auto()
    RUNE_ZONE = auto()
    CHAMPION_ZONE = auto()
    TRASH = auto()
    BANISHMENT = auto()

class CardType(Enum):
    UNIT = auto()       # Permanente
    GEAR = auto()       # Permanente (Attachment)
    SPELL = auto()      # Não-permanente
    RUNE = auto()       # Recurso
    LEGEND = auto()     # Objeto de Board
    BATTLEFIELD = auto() # Objeto de Board

class Domain(Enum):
    FURY = "R"    # Red
    CALM = "G"    # Green
    MIND = "B"    # Blue
    BODY = "O"    # Orange
    CHAOS = "P"   # Purple
    ORDER = "Y"   # Yellow
    NEUTRAL = "N" 

class Phase(Enum):
    START_PHASE = auto()
    MAIN_PHASE = auto()
    END_PHASE = auto()