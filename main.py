from game_engine import GameEngine
from deck_utils import load_decklist

def rodar_jogo():
    # 1. Carregamento
    data_a = load_decklist("decklistA.txt")
    data_b = load_decklist("decklistB.txt")

    if not data_a or not data_b:
        return

    # 2. Inicialização
    engine = GameEngine()
    engine.initialize_game(data_a, data_b)

    print("\n" + "="*60)
    print("       VERIFICAÇÃO DE MÃO INICIAL (SETUP)")
    print("="*60)

    # Armazenamos as mãos iniciais para referência
    maos_iniciais = {}
    for i, p in enumerate(engine.players):
        maos_iniciais[i] = [c.name for c in p.hand]
        status = "(+1 compra do Turno 1)" if i == 0 else "(Aguardando turno)"
        print(f"P{i} Mão Inicial {status}: {maos_iniciais[i]}")

    print("\n--- INICIANDO SIMULAÇÃO DE CANALIZAÇÃO ---")
    
    # 3. Simulação
    while any(len(p.rune_zone) < 12 for p in engine.players):
        # Apenas passamos o turno para ver a progressão
        engine.end_turn()
        
        if engine.turn_count > 15:
            break

    print("\n" + "="*60)
    print("       RESULTADO FINAL (MÃOS APÓS COMPRAS)")
    print("="*60)

    for i, p in enumerate(engine.players):
        print(f"\nJOGADOR {i}:")
        print(f"  Mão Inicial: {maos_iniciais[i]}")
        print(f"  Mão Final:   {[c.name for c in p.hand]}")
        print(f"  Total de Runas na Base: {len(p.rune_zone)}")
        print(f"  Cartas Restantes no Deck: {len(p.deck)}")

if __name__ == "__main__":
    rodar_jogo()