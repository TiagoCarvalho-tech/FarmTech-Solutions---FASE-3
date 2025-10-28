# Culturas escolhidas: açai, cupuaçu, banana e mamão. Essas são as culturas escolhidas pois são típicas da região e quis colocar mais de duas para o projeto fica rico.
# Área de cultivo: retângulo, pois é o formato mais comum de platações. 5 ha por cultura
# Numeros de ruas: 
    # Açaí: 100 ruas e 20 plantas/ruas
    # Cupuaçu: 85 ruas e 16 plantas/ruas
    # Banana: 165 ruas e 50 plantas/ruas
    # Mamão: 165 ruas e 50 plantas/rua



import json
import os

# Caminho absoluto da pasta onde o script está
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(BASE_DIR, "culturas.json")


ARQUIVO = "culturas.json"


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


def FarmTech(): 
    escolher_cultura = input('Escolha 1 das culturas a seguir: açaí, cupuaçu, banana e mamão: ').lower()
    
    largura = float(input('Informe a largura do terreno (m): '))
    comprimento = float(input('Informe o comprimento do terreno (m): '))
    area_total = largura * comprimento
    hectares = area_total / 10000

    nova_cultura = {
        'cultura': escolher_cultura,
        'largura': largura,
        'comprimento': comprimento,
        'area_m2': area_total
    }

    culturas.append(nova_cultura)
    salvar_culturas()


    print('\n--- DADOS CADASTRADOS ---')
    print(f"Cultura: {escolher_cultura}")
    print(f"Área total: {area_total:.2f} m² ({hectares:.2f} ha)")
    print("Aplicação de insumos:")
    print("→ Esterco curtido: 10 kg por cova")
    print("→ Superfosfato simples: 200 g por cova")
    print("→ Cloreto de potássio: 100 g por cova\n")


def saida_dados():
    if len(culturas) == 0:
        print(" Não há culturas cadastradas.")
    else:
        print("\n CULTURAS CADASTRADAS")
        for i, cultura in enumerate(culturas, start=1):
            print(f"{i}. {cultura}")
        print()


def atualizar_dados():
    if len(culturas) == 0:
        print(" Nenhuma cultura cadastrada.")
        return

    print("\nCulturas cadastradas:")
    for i, cultura in enumerate(culturas, start=1):
        print(f"{i}. {cultura}")

    entrada = input("Digite o número da cultura que você deseja atualizar: ").strip()
    if not entrada.isdigit():
        print(" Digite um número válido!")
        return

    posicao = int(entrada) - 1

    if 0 <= posicao < len(culturas):
        novo_nome = input("Digite o novo nome da cultura: ").lower()
        culturas[posicao] = novo_nome
        salvar_culturas()
        print(" Cultura atualizada com sucesso!\n")
    else:
        print(" Posição inválida!\n")


def deletar_dados():
    if len(culturas) == 0:
        print(" Nenhuma cultura cadastrada.")
        return

    print("\nCulturas cadastradas:")
    for i, cultura in enumerate(culturas, start=1):
        print(f"{i}. {cultura}")

    entrada = input("Digite o número da cultura que você deseja deletar: ").strip()
    if not entrada.isdigit():
        print(" Digite um número válido!")
        return

    posicao_deletar = int(entrada) - 1

    if 0 <= posicao_deletar < len(culturas):
        cultura_removida = culturas.pop(posicao_deletar)
        salvar_culturas()
        print(f" Cultura '{cultura_removida}' removida com sucesso!\n")
    else:
        print(" Posição inválida!\n")

def menu():
    while True:
        print("\n=====  MENU FARMTECH SOLUTIONS =====")
        print("1. Entrada de dados")
        print("2. Saída de dados (listar culturas)")
        print("3. Atualizar dados")
        print("4. Deletar dados")
        print("5. Sair do programa")

        entrada = input("Digite a opção que você deseja: ").strip()

        if not entrada.isdigit():
            print(" Digite apenas números!")
            continue

        opcao = int(entrada)
        print(f"Você escolheu: {opcao}")  

        if opcao == 1:
            FarmTech()
        elif opcao == 2:
            saida_dados()
        elif opcao == 3:
            atualizar_dados()
        elif opcao == 4: 
            deletar_dados()
        elif opcao == 5:
            print("👋 Saindo do programa. Até logo!")
            break
        else:
            print("❌ Opção inválida.")


menu()
