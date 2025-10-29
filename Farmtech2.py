import json
import os
import random
import cx_Oracle



# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# ARQUIVO = os.path.join(BASE_DIR, "culturas.json")


ARQUIVO = "/Users/tiagocarvalho/Library/CloudStorage/OneDrive-Pessoal/Projetos_FIAP/culturas.json"


culturas = []
historico = []


# Código referente a fase 1
def carregar_culturas():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def salvar_culturas():
    with open(ARQUIVO, "w") as f:
        json.dump(culturas, f, indent=4)


culturas = carregar_culturas()



def cadastrar_cultura():
    escolher_cultura = input(
        "Escolha 1 das culturas a seguir: açaí, cupuaçu, banana ou mamão: "
    ).lower()

    try:
        largura = float(input("Informe a largura do terreno (m): "))
        comprimento = float(input("Informe o comprimento do terreno (m): "))
    except ValueError:
        print(" Digite apenas números válidos!\n")
        return

    area_total = largura * comprimento
    hectares = area_total / 10000

    nova_cultura = {
        "cultura": escolher_cultura,
        "largura": largura,
        "comprimento": comprimento,
        "area_m2": area_total,
        "hectares": hectares,
    }

    culturas.append(nova_cultura)
    salvar_culturas()

    print("\n--- DADOS CADASTRADOS ---")
    print(f"Cultura: {escolher_cultura}")
    print(f"Área total: {area_total:.2f} m² ({hectares:.2f} ha)")
    print("Aplicação de insumos:")
    print("→ Esterco curtido: 10 kg por cova")
    print("→ Superfosfato simples: 200 g por cova")
    print("→ Cloreto de potássio: 100 g por cova\n")


def listar_culturas():
    if not culturas:
        print(" Nenhuma cultura cadastrada.\n")
        return

    print("\n=== CULTURAS CADASTRADAS ===")
    for i, cultura in enumerate(culturas, start=1):
        print(f"{i}. {cultura['cultura'].capitalize()} - {cultura['area_m2']:.2f} m²")
    print()


def atualizar_cultura():
    if not culturas:
        print(" Nenhuma cultura cadastrada.\n")
        return

    listar_culturas()
    entrada = input("Digite o número da cultura que deseja atualizar: ").strip()

    if not entrada.isdigit():
        print(" Digite um número válido!\n")
        return

    pos = int(entrada) - 1
    if 0 <= pos < len(culturas):
        novo_nome = input("Digite o novo nome da cultura: ").lower()
        culturas[pos]["cultura"] = novo_nome
        salvar_culturas()
        print(" Cultura atualizada com sucesso!\n")
    else:
        print(" Posição inválida!\n")


def deletar_cultura():
    if not culturas:
        print(" Nenhuma cultura cadastrada.\n")
        return

    listar_culturas()
    entrada = input("Digite o número da cultura que deseja deletar: ").strip()

    if not entrada.isdigit():
        print(" Digite um número válido!\n")
        return

    pos = int(entrada) - 1
    if 0 <= pos < len(culturas):
        cultura_removida = culturas.pop(pos)
        salvar_culturas()
        print(f" Cultura '{cultura_removida['cultura']}' removida com sucesso!\n")
    else:
        print(" Posição inválida!\n")


# Código referente a fase 2
def coletar_dados_automaticos():
    if not culturas:
        print(" Cadastre ao menos uma cultura antes!\n")
        return

    cultura = random.choice(culturas)["cultura"]

    umidade = random.uniform(30, 90)
    ph = random.uniform(4, 8)
    n = random.choice([True, False])
    p = random.choice([True, False])
    k = random.choice([True, False])

    irrigacao = "Ligada" if (umidade < 60 and 6 <= ph <= 7 and n and p and k) else "Desligada"

    registro = {
        "cultura": cultura,
        "umidade": round(umidade, 2),
        "ph": round(ph, 2),
        "N": n,
        "P": p,
        "K": k,
        "irrigacao": irrigacao,
        "modo": "automático",
    }

    historico.append(registro)

    print("\n--- COLETA AUTOMÁTICA ---")
    print(f"Cultura: {cultura}")
    print(f"Umidade: {umidade:.2f}%")
    print(f"pH: {ph:.2f}")
    print(f"N: {n}, P: {p}, K: {k}")
    print(f"💧 Irrigação: {irrigacao}\n")


def inserir_dados_manualmente():
    if not culturas:
        print(" Nenhuma cultura cadastrada!\n")
        return

    nome = input("Digite o nome da cultura: ").lower()

    try:
        umidade = float(input("Umidade (%): "))
        ph = float(input("pH (0-14): "))
        n = bool(int(input("N presente? (1=Sim, 0=Não): ")))
        p = bool(int(input("P presente? (1=Sim, 0=Não): ")))
        k = bool(int(input("K presente? (1=Sim, 0=Não): ")))
    except ValueError:
        print(" Digite valores numéricos válidos!\n")
        return

    irrigacao = "Ligada" if (umidade < 60 and 6 <= ph <= 7 and n and p and k) else "Desligada"

    historico.append({
        "cultura": nome,
        "umidade": umidade,
        "ph": ph,
        "N": n,
        "P": p,
        "K": k,
        "irrigacao": irrigacao,
        "modo": "manual",
    })

    print(f" Irrigação {irrigacao} registrada para {nome}.\n")


def exibir_historico():
    if not historico:
        print(" Nenhum dado registrado ainda.\n")
        return
    print("\n=== HISTÓRICO DE COLETAS ===")
    for i, h in enumerate(historico, start=1):
        print(f"{i}. Cultura: {h['cultura']}, Umidade: {h['umidade']}%, pH: {h['ph']}, Irrigação: {h['irrigacao']}, Modo: {h['modo']}")
    print()


def exportar_json():
    with open("dados_solo.json", "w") as f:
        json.dump(historico, f, indent=4)
    print(" Dados exportados com sucesso para dados_solo.json!\n")


def gravar_banco():
    try:
        conn = cx_Oracle.connect("usuario/senha@localhost/XEPDB1")
        cur = conn.cursor()
        for h in historico:
            cur.execute("""
                INSERT INTO IRRIGACAO (CULTURA, UMIDADE, PH, N, P, K, IRRIGACAO, MODO)
                VALUES (:1, :2, :3, :4, :5, :6, :7, :8)
            """, (h["cultura"], h["umidade"], h["ph"], h["N"], h["P"], h["K"], h["irrigacao"], h["modo"]))
        conn.commit()
        print(" Dados gravados no Oracle com sucesso!\n")
    except Exception as e:
        print(" Erro ao gravar no banco:", e)
    finally:
        try:
            conn.close()
        except:
            pass


# Menu unificado
def menu():
    while True:
        print("\n===== 🌾 MENU FARMTECH SOLUTIONS =====")
        print("1. Cadastrar cultura")
        print("2. Listar culturas")
        print("3. Atualizar cultura")
        print("4. Deletar cultura")
        print("5. Coletar dados automáticos (sensores)")
        print("6. Inserir dados manualmente")
        print("7. Exibir histórico de coletas")
        print("8. Exportar histórico para JSON")
        print("9. Gravar dados no Banco Oracle")
        print("10. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cultura()
        elif opcao == "2":
            listar_culturas()
        elif opcao == "3":
            atualizar_cultura()
        elif opcao == "4":
            deletar_cultura()
        elif opcao == "5":
            coletar_dados_automaticos()
        elif opcao == "6":
            inserir_dados_manualmente()
        elif opcao == "7":
            exibir_historico()
        elif opcao == "8":
            exportar_json()
        elif opcao == "9":
            gravar_banco()
        elif opcao == "10":
            print("👋 Saindo do sistema FarmTech Solutions. Até logo!")
            break
        else:
            print(" Opção inválida, tente novamente.\n")



if __name__ == "__main__":
    menu()