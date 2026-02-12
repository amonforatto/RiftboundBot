import sqlite3
import os
from dataclasses import dataclass
from enums import CardType, Domain

@dataclass
class CardTemplate:
    id: int
    name: str
    energy_cost: int
    power_cost: int
    domain: Domain
    might: int
    raw_text: str
    image_path: str
    card_type: CardType
    is_champion: bool = False 

DB_CARDS = {}

def load_card_database(db_filename: str):
    if not os.path.isfile(db_filename):
        print(f"ERRO FATAL: Arquivo '{db_filename}' não encontrado.")
        return

    print(f"--- Lendo: {db_filename} ---")
    conn = None
    try:
        conn = sqlite3.connect(db_filename)
        cursor = conn.cursor()
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tabelas = cursor.fetchall()
        if not tabelas:
            print("ERRO: Banco vazio.")
            return
        nome_tabela = tabelas[0][0]

        sql = f"SELECT rowid, [Nome da carta], [Energia], [Custo Power], [Domínio], [Might], [Tipo], [Texto da carta], [caminho_imagem] FROM [{nome_tabela}]"
        cursor.execute(sql)
        rows = cursor.fetchall()
        
        for row in rows:
            db_id, nome, energia, custo_power, dominio_str, might, tipo_str, texto, img = row
            
            might_val = might if might else 0
            energy_val = energia if energia else 0
            power_val = custo_power if custo_power else 0
            
            # --- LÓGICA DE CLASSIFICAÇÃO ---
            is_champion_flag = False
            tipo_final = CardType.SPELL 
            tipo_str_upper = str(tipo_str).upper()

            # REGRA DA VÍRGULA (Detecta Champions)
            if "," in nome:
                tipo_final = CardType.UNIT
                is_champion_flag = True
            else:
                if "CHAMPION" in tipo_str_upper:
                    tipo_final = CardType.UNIT
                    is_champion_flag = True
                elif "UNKNOWN" in tipo_str_upper:
                    tipo_final = CardType.UNIT if might_val > 0 else CardType.SPELL
                else:
                    try:
                        tipo_final = CardType[tipo_str_upper]
                    except:
                        tipo_final = CardType.UNIT if might_val > 0 else CardType.SPELL

            try:
                dom_final = Domain[str(dominio_str).upper()]
            except:
                dom_final = Domain.NEUTRAL

            card = CardTemplate(
                id=db_id,
                name=nome,
                energy_cost=energy_val,
                power_cost=power_val,
                domain=dom_final,
                might=might_val,
                raw_text=texto,
                image_path=img,
                card_type=tipo_final,
                is_champion=is_champion_flag
            )
            
            DB_CARDS[card.name] = card
            
        print(f"Sucesso! {len(DB_CARDS)} cartas carregadas.")
        
    except Exception as e:
        print(f"Erro Crítico: {e}")
        import traceback
        traceback.print_exc()
    finally:
        if conn: conn.close()

# --- FUNÇÃO DE VISUALIZAÇÃO ---
def print_card_details(card_name):
    if card_name not in DB_CARDS:
        print(f"\n[ERRO] Carta '{card_name}' não encontrada no banco!")
        return

    c = DB_CARDS[card_name]
    print(f"\n{'='*40}")
    print(f" DETALHES DA CARTA: {c.name}")
    print(f"{'='*40}")
    print(f" ID Interno   : {c.id}")
    print(f" Tipo         : {c.card_type.name}")
    print(f" É Champion?  : {'SIM' if c.is_champion else 'Não'}")
    print(f" Domínio      : {c.domain.name}")
    print(f"{'-'*40}")
    print(f" Custo        : {c.energy_cost} Energia / {c.power_cost} Power")
    print(f" Might (Stats): {c.might}")
    print(f"{'-'*40}")
    print(f" Texto Original:")
    print(f" \"{c.raw_text}\"")
    print(f"{'-'*40}")
    print(f" Caminho IMG  : {c.image_path}")
    print(f"{'='*40}\n")

if __name__ == "__main__":
    load_card_database("riftbound_final.db")
    
    # Teste da Vi
    print_card_details("Vi, Destructive")
    
    # Se quiser testar outra carta aleatória, descomente a linha abaixo:
    # print_card_details("Nome de Outra Carta Aqui")