import json
import csv

# Nome do arquivo JSON original
arquivo_json = "dados_solo.json"

# Nome do novo arquivo CSV que será criado
arquivo_csv = "dados_solo.csv"

# Ler o arquivo JSON
with open(arquivo_json, "r", encoding="utf-8") as f:
    dados = json.load(f)

# Escrever o arquivo CSV
with open(arquivo_csv, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=dados[0].keys())
    writer.writeheader()
    writer.writerows(dados)

print("✅ Conversão concluída! Arquivo 'dados_solo.csv' criado com sucesso.")
