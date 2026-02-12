import random
from typing import List
from enums import Zone, Phase, CardType, Domain
from card_data import CardTemplate
from game_objects import Player, Unit, GameObject, Lane

class GameEngine:
    def __init__(self):
        self.players: List[Player] = []
        self.board: List[Lane] = [] 
        self.turn_count = 0
        self.active_player_idx = 0
        self.phase = Phase.START_PHASE
        self.game_over = False # Controle de fim de jogo
        self._id_counter = 2000

    def check_victory_condition(self):
        """Verifica se algum jogador atingiu 8 pontos."""
        for p in self.players:
            if p.points >= 8:
                self.game_over = True
                print(f"\n*** VITÓRIA! JOGADOR {p.index} ATINGIU {p.points} PONTOS! ***")
                return p.index
        return None

    def add_points(self, p_idx: int, amount: int):
        """Adiciona pontos e checa vitória imediatamente."""
        self.players[p_idx].points += amount
        print(f"P{p_idx} ganhou {amount} ponto(s). Total: {self.players[p_idx].points}")
        self.check_victory_condition()

    def _get_id(self):
        self._id_counter += 1
        return self._id_counter

    def _create_mock(self, name, ctype=CardType.BATTLEFIELD):
        return CardTemplate(999, name, 0, 0, Domain.NEUTRAL, 0, "", "", ctype)

    def initialize_game(self, p0_data: dict, p1_data: dict):
        self.players = [Player(0), Player(1)]
        setup_data = [p0_data, p1_data]

        mock_base = self._create_mock("The Base")
        self.board = [
            Lane(mock_base, 0, 'BASE', owner_id=0),
            Lane(mock_base, 1, 'BASE', owner_id=1)
        ]

        for i, p_data in enumerate(setup_data):
            bfs = p_data.get('battlefields', [])
            chosen_bf = bfs[0] if bfs else self._create_mock(f"Battlefield {i}")
            self.board.append(Lane(chosen_bf, 2 + i, 'BATTLEFIELD', owner_id=-1))

        for i, p in enumerate(self.players):
            data = setup_data[i]
            p.legend = data.get('legend')
            champ_name = data.get('champion_name')

            for tmpl in data.get('runes', []):
                p.rune_deck.append(GameObject(tmpl, self._get_id(), i))
            random.shuffle(p.rune_deck)

            raw_templates = data.get('deck', [])
            champ_extracted = False
            for t in raw_templates:
                if not champ_extracted and t.name == champ_name:
                    card = GameObject(t, self._get_id(), i)
                    card.zone = Zone.CHAMPION_ZONE
                    p.champion_zone.append(card)
                    p.chosen_champion = t
                    champ_extracted = True
                else:
                    p.deck.append(GameObject(t, self._get_id(), i))
            
            random.shuffle(p.deck)
            for _ in range(4): self.draw_card(i)

        self.turn_count = 1
        self.active_player_idx = 0
        self.start_turn()

    def start_turn(self):
        p = self.players[self.active_player_idx]
        self.phase = Phase.START_PHASE
        
        # 1. Ready Step
        self._step_ready(p)
        # 2. Energy Step
        self._step_energy(p)
        # 3. Channel Step (AQUI ESTÁ A REGRA 2/3)
        self._step_channel(p)
        # 4. Draw Step
        self.draw_card(p.index)
        
        self.phase = Phase.MAIN_PHASE

    def _step_ready(self, player):
        for r in player.rune_zone: r.ready()
        for zone in self.board:
            units = zone.p0_units if player.index == 0 else zone.p1_units
            for u in units: u.ready()

    def _step_energy(self, player):
        player.energy = sum(1 for r in player.rune_zone if not r.is_exhausted)

    def _step_channel(self, player):
        # REGRA: P1 no Turno 1 canaliza 3. Todos os outros casos canalizam 2.
        amount = 3 if (self.turn_count == 1 and player.index == 1) else 2
        
        for _ in range(amount):
            if player.rune_deck:
                rune_obj = player.rune_deck.pop(0)
                rune_obj.zone = Zone.RUNE_ZONE
                player.rune_zone.append(rune_obj)
                rune_obj.ready()
        
        self._step_energy(player)

    def end_turn(self):
        # Cleanup
        for zone in self.board:
            all_units = zone.p0_units + zone.p1_units
            for u in all_units: u.full_heal()
        
        self.active_player_idx = 1 - self.active_player_idx
        if self.active_player_idx == 0:
            self.turn_count += 1
        
        self.start_turn()

    def draw_card(self, p_idx):
        p = self.players[p_idx]
        if p.deck:
            c = p.deck.pop(0)
            p.hand.append(c)

    def get_available_power(self): # Helper para o Player
        pass