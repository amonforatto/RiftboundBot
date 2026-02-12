from game_engine import GameEngine
from deck_utils import parse_full_decklist

deck1_txt = """
Legend: Garen
Champion: Garen, Rugged
MainDeck: 40 Garen, Rugged
Runes: 12 Body Rune
Battlefields: 1 Field
"""

deck2_txt = """
Legend: Annie
Champion: Annie, Fiery
MainDeck: 40 Annie, Fiery
Runes: 12 Chaos Rune
Battlefields: 1 Field
"""

def simular():
    print("=== TESTE DE LOGICA: CANALIZAÇÃO E PROGRESSÃO ===\n")
    
    data0 = parse_full_decklist(deck1_txt)
    data1 = parse_full_decklist(deck2_txt)

    engine = GameEngine()
    engine.initialize_game(data0, data1)

    # Função para mostrar o status atual
    def mostrar_status():
        p = engine.players[engine.active_player_idx]
        print(f"ROUND {engine.turn_count} | Turno do Jogador {p.index}")
        for i, player in enumerate(engine.players):
            print(f"  P{i}: Runas em Jogo: {len(player.rune_zone)}/12 | Energia: {player.energy} | Cartas na Mão: {len(player.hand)}")
        print("-" * 50)

    # Loop de simulação
    # O jogo continua enquanto algum jogador tiver menos de 12 runas
    while any(len(p.rune_zone) < 12 for p in engine.players):
        mostrar_status()
        engine.end_turn()

    # Resultado Final
    print("\n=== RESULTADO FINAL (AMBOS COM 12 RUNAS) ===")
    mostrar_status()

if __name__ == "__main__":
    simular()