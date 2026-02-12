import re
import os
from card_data import DB_CARDS, CardTemplate
from enums import CardType, Domain

def get_or_create_mock(card_name: str, forced_type=None):
    clean_name = card_name.strip()
    if clean_name in DB_CARDS:
        return DB_CARDS[clean_name]
    if not forced_type:
        forced_type = CardType.UNIT
    return CardTemplate(9999, clean_name, 1, 0, Domain.NEUTRAL, 1, "[MOCK]", "", forced_type)

def parse_full_decklist(deck_text: str):
    data = {'legend': None, 'champion_name': None, 'deck': [], 'runes': [], 'battlefields': []}
    lines = deck_text.split('\n')
    current_section = None

    for line in lines:
        line = line.strip()
        if not line: continue

        if ":" in line:
            parts = line.split(":", 1)
            header = parts[0].lower()
            content = parts[1].strip()

            if "legend" in header: current_section = "legend"
            elif "champion" in header: current_section = "champion"
            elif "main" in header: current_section = "deck"
            elif "rune" in header: current_section = "runes"
            elif "battle" in header: current_section = "bfs"

            if content: line = content
            else: continue

        if not current_section: continue

        match = re.match(r"(\d+)\s+(.+)", line)
        qty = int(match.group(1)) if match else 1
        name = match.group(2).strip() if match else line
            
        if current_section == "legend":
            data['legend'] = get_or_create_mock(name, CardType.LEGEND)
        elif current_section == "champion":
            data['champion_name'] = name
        elif current_section == "deck":
            tmpl = get_or_create_mock(name, CardType.UNIT)
            for _ in range(qty): data['deck'].append(tmpl)
        elif current_section == "runes":
            tmpl = get_or_create_mock(name, CardType.RUNE)
            for _ in range(qty): data['runes'].append(tmpl)
        elif current_section == "bfs":
            tmpl = get_or_create_mock(name, CardType.BATTLEFIELD)
            for _ in range(qty): data['battlefields'].append(tmpl)

    return data

def load_decklist(filepath):
    """Lê o arquivo .txt e retorna os dados processados."""
    if not os.path.exists(filepath):
        print(f"ERRO: O arquivo {filepath} não foi encontrado!")
        return None
    
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read()
    return parse_full_decklist(content)