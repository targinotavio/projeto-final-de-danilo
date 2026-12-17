"""
Discentes do projeto:
    Otávio Murilo Rocha Targino
    Talles Rafael Machado da Silva
    Vitor Arthur Lopes de Lucena
"""
import os

# ===Sétima aula Cibergrid - Funções de Ranking===
ARQUIVO_RANKING = "ranking.txt"

def salvar_pontuacao(nome_jogador, pontuacao, caminho_arquivo):
    with open(caminho_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome_jogador};{pontuacao}\n")

def exibir_ranking(caminho_arquivo):
    print("\n-----RANKING-----")
    if not os.path.exists(caminho_arquivo):
        print("Nenhum registro encontrado ainda.")
        return
    
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()
        if not linhas:
            print("O ranking está vazio.")
        else:
            for linha in linhas:
                dados = linha.strip().split(";")
                if len(dados) == 2:
                    jogador, pontos = dados
                    print(f"Jogador: {jogador} | Pontuação: {pontos}")

# ===Primeira aula Cibergrid - Missão Resgate===
nome = input("Digite seu nome: ")
vida = 100
pontuação = 100
energia = 100

# ===Segunda aula Cibergrid - Missão Resgate===
print("-----Bem vindos ao jogo-----")
print(f"Nome: {nome}")
print(f"Vida: {vida}")
print(f"Pontuação: {pontuação}")
print(f"Energia: {energia}")

# ===Terceira aula Cibergrid - Missão Resgate===
inventario = []
inventario.append("Chave de Acesso")

# ===Quarta aula Cibergrid - Missão Resgate===
mapa = [
    ["P", ".", "D", ".", "F"],
    [".", "F", ".", "D", "."],
    [".", ".", ".", "F", "."],
    ["D", ".", "F", ".", "S"],
    [".", ".", ".", ".", "."]
]

# Menu do jogo
jogo_ativo = False
while not jogo_ativo:
    print("\n-----MENU-----")
    print("1-Novo jogo\n2-Inventário\n3-Sair\n4-Testar mapa\n5-Exibir Ranking")
    opcao = input("Escolha sua opção: ")
    match opcao:
        case "1":
            if vida >= 80:
                print("Jogo iniciado!")
                jogo_ativo = True
            else:
                print("Vida insuficiente!")
        case "2":
            for item in inventario:
                print(item)
            print(f"Total de itens: {len(inventario)}")
        case "3":
            print("Sair")
            break
        case "4":
            i = 0
            while i < len(mapa):
                j = 0
                while j < len(mapa[i]):
                    print(mapa[i][j], end=" ")
                    j += 1
                print()
                i += 1
            linha_alvo = input("Digite a linha do alvo (0-4): ")
            coluna_alvo = input("Digite a coluna do alvo (0-4): ")
            if linha_alvo in ["0", "1", "2", "3", "4"] and coluna_alvo in ["0", "1", "2", "3", "4"]:
                i = int(linha_alvo)
                j = int(coluna_alvo)
                anterior = mapa[i][j]
                mapa[i][j] = "X"
                for linha in mapa:
                    for coluna in linha:
                        print(coluna, end=" ")
                    print()
                mapa[i][j] = anterior
            else:
                print("Coordenada inválida!")
        case "5":
            exibir_ranking(ARQUIVO_RANKING)
        case _:
            print("Opção não encontrada!")

# ===Quinta aula Cibergrid - Missão Resgate===
linha_atual = 0
coluna_atual = 0
partida_iniciada = jogo_ativo # Guarda se o jogador realmente entrou na partida

while jogo_ativo and vida > 0:
    for linha in mapa:
        for coluna in linha:
            print(coluna, end=" ")
        print()
    print(f"Vida: {vida} | Pontuação: {pontuação}")
    comando = input("W/A/S/D para mover ou Q para sair: ").upper()
    nova_linha = linha_atual
    nova_coluna = coluna_atual
    match comando:
        case "W":
            nova_linha -= 1
        case "A":
            nova_coluna -= 1
        case "S":
            nova_linha += 1
        case "D":
            nova_coluna += 1
        case "Q":
            print("Missão encerrada!")
            break
        case _:
            print("Comando inválido!")
            continue
    if not (0 <= nova_linha < 5 and 0 <= nova_coluna < 5):
        print("Não pode sair do mapa!")
    else:
        if mapa[nova_linha][nova_coluna] == "D":
            pontuação += 20
            inventario.append("Pacote de dados")
            print("Pacote de dados coletado!")
        elif mapa[nova_linha][nova_coluna] == "F":
            vida -= 20
            print("Você perdeu 20 de vida!")
        elif mapa[nova_linha][nova_coluna] == "S":
            print("Você venceu!")
            jogo_ativo = False
        mapa[linha_atual][coluna_atual] = "."
        linha_atual = nova_linha
        coluna_atual = nova_coluna
        mapa[linha_atual][coluna_atual] = "P"

if vida <= 0:
    print("Fim de jogo!")

# ===Integração do Ranking ao encerrar a partida===
if partida_iniciada:
    salvar_pontuacao(nome, pontuação, ARQUIVO_RANKING)
    print("\nSua pontuação foi salva no ranking!")
    exibir_ranking(ARQUIVO_RANKING)
