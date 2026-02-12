from typing import List
from enums import Zone, CardType, Domain
from card_data import CardTemplate

class GameObject:
    def __init__(self, template: CardTemplate, instance_id: int, owner_idx: int):
        self.template = template
        self.instance_id = instance_id
        self.owner_idx = owner_idx
        self.zone = Zone.DECK
        self.is_exhausted = False  # Estado: Ready ou Exhausted

    @property
    def name(self):
        return self.template.name

    def exhaust(self):
        self.is_exhausted = True

    def ready(self):
        self.is_exhausted = False

    def __repr__(self):
        status = "EXH" if self.is_exhausted else "RDY"
        return f"<{self.name} [{status}]>"

class Unit(GameObject):
    def __init__(self, template: CardTemplate, instance_id: int, owner_idx: int):
        super().__init__(template, instance_id, owner_idx)
        self._base_might = template.might
        self.damage_taken = 0
        self.buffs = 0
        self.lane_index = -1
        self.exhaust() # Unidades entram Exhausted (Enjoo de invocação)

    @property
    def might(self):
        return max(0, self._base_might + self.buffs)

    @property
    def is_alive(self):
        return self.damage_taken < self.might

    def take_damage(self, amount: int):
        self.damage_taken += amount
        return self.is_alive

    def full_heal(self):
        self.damage_taken = 0

class Lane:
    def __init__(self, template: CardTemplate, lane_id: int, zone_type: str, owner_id: int = -1):
        self.template = template
        self.lane_id = lane_id
        self.zone_type = zone_type # 'BASE' ou 'BATTLEFIELD'
        self.owner_id = owner_id   # -1 para campos neutros
        self.p0_units: List[Unit] = []
        self.p1_units: List[Unit] = []

    def add_unit(self, unit, player_idx):
        if player_idx == 0: self.p0_units.append(unit)
        else: self.p1_units.append(unit)
        unit.lane_index = self.lane_id

    def __repr__(self):
        tipo = "BASE" if self.zone_type == 'BASE' else "BF"
        dono = f"P{self.owner_id}" if self.owner_id != -1 else "Neutro"
        return f"[{tipo} {self.lane_id} {dono}: {self.template.name}]"

class Player:
    def __init__(self, index: int):
        self.index = index
        self.life = 20
        self.points = 0  # Contador de vitória
        self.energy = 0
        self.legend = None
        self.chosen_champion = None
        
        self.deck = []
        self.hand = []
        self.rune_deck = []
        self.rune_zone = []
        self.champion_zone = []
        self.trash = []

    def get_available_power(self):
        """Retorna o Power (símbolos de domínio) das runas Ready."""
        power_map = {d: 0 for d in Domain}
        for rune in self.rune_zone:
            if not rune.is_exhausted:
                power_map[rune.template.domain] += 1
        return power_map