import os
import random

# Lista de versos simples para compor poesias
versos = [
    "O sol nasceu com brilho e cor,",
    "A brisa leve traz o amor.",
    "No céu dançam nuvens de algodão,",
    "A noite canta sua canção.",
    "Flores desabrocham sem temor,",
    "O tempo passa com esplendor.",
    "Estrelas piscam no infinito,",
    "A lua sorri num céu bonito.",
    "O mar sussurra em tom sereno,",
    "O vento sopra um som ameno."
]

# Caminho da pasta onde os arquivos serão salvos
pasta_destino = r"C:\projetos\ifs\python"

# Garante que a pasta existe
os.makedirs(pasta_destino, exist_ok=True)

# Pergunta ao usuário quantas poesias deseja criar
quantidade = int(input("Quantas poesias você quer criar? "))

for i in range(1, quantidade + 1):
    nome_arquivo = os.path.join(pasta_destino, f"poesia_{i}.txt")
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write("Poesia " + str(i) + "\n\n")
        poema = random.sample(versos, 4)  # Seleciona 4 versos aleatórios
        f.write("\n".join(poema))
    print(f"Poesia {i} criada: {nome_arquivo}")