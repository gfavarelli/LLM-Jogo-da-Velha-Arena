import re
from ollama import chat

# =====================================
# CONFIGURAÇÃO DOS MODELOS
# =====================================

#MODELO_X = "qwen3:4b"
#MODELO_O = "gemma3:4b"

MODELO_X = "qwen3:1.7b"
MODELO_O = "gemma3:1b"


# =====================================
# EXIBIÇÃO
# =====================================

def exibir_tabuleiro(tabuleiro):
    print("\n")

    print(f" {tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]}")
    print("---+---+---")
    print(f" {tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]}")
    print("---+---+---")
    print(f" {tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}")

    print("\n")


def gerar_tabuleiro_para_llm(tabuleiro):

    valores = []

    for i, posicao in enumerate(tabuleiro):

        if posicao == " ":
            valores.append(str(i))
        else:
            valores.append(posicao)

    return f"""
 {valores[0]} | {valores[1]} | {valores[2]}
-----------
 {valores[3]} | {valores[4]} | {valores[5]}
-----------
 {valores[6]} | {valores[7]} | {valores[8]}
"""


# =====================================
# REGRAS DO JOGO
# =====================================

def fazer_jogada(tabuleiro, posicao, jogador):

    if posicao < 0 or posicao > 8:
        return False

    if tabuleiro[posicao] != " ":
        return False

    tabuleiro[posicao] = jogador

    return True


def verificar_vitoria(tabuleiro):

    combinacoes_vencedoras = [

        # linhas
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        # colunas
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        # diagonais
        [0, 4, 8],
        [2, 4, 6]
    ]

    for a, b, c in combinacoes_vencedoras:

        if (
            tabuleiro[a] != " "
            and tabuleiro[a] == tabuleiro[b]
            and tabuleiro[b] == tabuleiro[c]
        ):
            return tabuleiro[a]

    return None


def verificar_empate(tabuleiro):
    return " " not in tabuleiro


def trocar_jogador(jogador):

    if jogador == "X":
        return "O"

    return "X"


# =====================================
# LLM
# =====================================

def obter_jogada_llm(modelo, tabuleiro, jogador, historico):

    posicoes_disponiveis = [
        str(i)
        for i, valor in enumerate(tabuleiro)
        if valor == " "
    ]

    prompt = f"""
Você está jogando Jogo da Velha.

Você é o jogador {jogador}.

Tabuleiro atual:

{gerar_tabuleiro_para_llm(tabuleiro)}

Posições disponíveis:
{", ".join(posicoes_disponiveis)}

REGRAS:
1. Escolha apenas UMA posição disponível.
2. Responda SOMENTE com o número.
3. Não explique.
4. Não escreva frases.
5. Apenas o número.
"""

    # Adiciona a nova pergunta ao histórico
    historico.append({
        "role": "user",
        "content": prompt
    })

    resposta = chat(
        model=modelo,
        messages=historico
    )

    texto = resposta.message.content.strip()

    # Adiciona a resposta ao histórico
    historico.append({
        "role": "assistant",
        "content": texto
    })

    print(f"{modelo} respondeu -> {texto}")

    numeros = re.findall(r'\d+', texto)

    if numeros:
        return int(numeros[0])

    return -1


# =====================================
# PARTIDA
# =====================================

def iniciar_jogo():

    tabuleiro = [" "] * 9

    jogador_atual = "X"
    
    # Histórico de mensagens para cada modelo (manter contexto)
    historico_X = []
    historico_O = []

    print("=" * 50)
    print("      ARENA LLM - JOGO DA VELHA")
    print("=" * 50)
    print(f"X = {MODELO_X}")
    print(f"O = {MODELO_O}")
    print("=" * 50)

    while True:

        exibir_tabuleiro(tabuleiro)

        if jogador_atual == "X":
            modelo = MODELO_X
            historico = historico_X
        else:
            modelo = MODELO_O
            historico = historico_O

        jogada_realizada = False
        print(f"Vez de {modelo} ({jogador_atual})")
        for tentativa in range(3):

            posicao = obter_jogada_llm(
                modelo,
                tabuleiro,
                jogador_atual,
                historico
            )

            print(
                f"{modelo} escolheu posição {posicao}"
            )

            if fazer_jogada(
                tabuleiro,
                posicao,
                jogador_atual
            ):
                jogada_realizada = True
                break

            print(
                f"Jogada inválida. Tentativa {tentativa + 1}/3"
            )

        if not jogada_realizada:

            print(
                f"{modelo} falhou ao realizar uma jogada válida."
            )

            vencedor = trocar_jogador(
                jogador_atual
            )

            print(
                f"Vitória automática de {vencedor}"
            )

            return vencedor

        vencedor = verificar_vitoria(tabuleiro)

        if vencedor:

            exibir_tabuleiro(tabuleiro)

            print("=" * 50)
            print(f"VENCEDOR: {vencedor}")
            print("=" * 50)

            return vencedor

        if verificar_empate(tabuleiro):

            exibir_tabuleiro(tabuleiro)

            print("=" * 50)
            print("EMPATE")
            print("=" * 50)

            return "EMPATE"

        jogador_atual = trocar_jogador(
            jogador_atual
        )


# =====================================
# EXECUÇÃO
# =====================================

if __name__ == "__main__":

    resultado = iniciar_jogo()

    print(f"\nResultado final: {resultado}")