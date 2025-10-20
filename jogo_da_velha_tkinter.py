import tkinter as tk
from tkinter import messagebox

# Cores e fontes
COR_BG = "#f0f4f8"
COR_TABULEIRO = "#727272"
COR_TEXTO = "#333333"
COR_BOTAO = "#4a90e2"
COR_BOTAO_TEXTO = "#FFFFFF"
FONTE_JOGO = ("Helvetica", 32)
FONTE_PLACAR = ("Helvetica", 14)

# Variáveis globais
jogador_atual = "X"
pontuacao = {"X": 0, "O": 0}
botoes = []

# Criar janela principal
janela = tk.Tk()
janela.title("Jogo da Velha")
janela.configure(bg=COR_BG)

# Função para verificar vencedor
def verificar_vencedor():
    combinacoes = [
        # Linhas
        [(0,0), (0,1), (0,2)],
        [(1,0), (1,1), (1,2)],
        [(2,0), (2,1), (2,2)],
        # Colunas
        [(0,0), (1,0), (2,0)],
        [(0,1), (1,1), (2,1)],
        [(0,2), (1,2), (2,2)],
        # Diagonais
        [(0,0), (1,1), (2,2)],
        [(0,2), (1,1), (2,0)],
    ]

    for combinacao in combinacoes:
        valores = [botoes[i][j]['text'] for i,j in combinacao]
        if valores == ["X"]*3:
            return "X"
        elif valores == ["O"]*3:
            return "O"

    # Verifica se todos os botões estão preenchidos (empate)
    if all(botoes[i][j]['text'] != "" for i in range(3) for j in range(3)):
        return "Empate"

    return None

# Função de jogada
def jogar(i, j):
    global jogador_atual
    if botoes[i][j]['text'] == "":
        botoes[i][j]['text'] = jogador_atual
        vencedor = verificar_vencedor()
        if vencedor:
            if vencedor != "Empate":
                pontuacao[vencedor] += 1
                atualizar_placar()
                messagebox.showinfo("Fim de Jogo", f"O jogador {vencedor} venceu!")
            else:
                messagebox.showinfo("Empate", "A partida terminou em empate!")
            reiniciar_tabuleiro()
        else:
            jogador_atual = "O" if jogador_atual == "X" else "X"

# Atualiza rótulos de pontuação
def atualizar_placar():
    label_pontos_x.config(text=f"Jogador X: {pontuacao['X']}")
    label_pontos_o.config(text=f"Jogador O: {pontuacao['O']}")

# Limpa o tabuleiro (sem zerar placar)
def reiniciar_tabuleiro():
    global jogador_atual
    for i in range(3):
        for j in range(3):
            botoes[i][j]['text'] = ""
    jogador_atual = "X"

# Zera placar e tabuleiro
def zerar_placar():
    pontuacao["X"] = 0
    pontuacao["O"] = 0
    atualizar_placar()
    reiniciar_tabuleiro()

# Exibe créditos
def mostrar_creditos():
    messagebox.showinfo("Créditos", "Projeto Jogo da Velha\nAutores:Gabriel Olivier\nProfessor(a):Professor Alexandre")

# 🧮 Placar de Pontuação (linha 0)
label_pontos_x = tk.Label(janela, text="Jogador X: 0", font=FONTE_PLACAR, bg=COR_BG, fg=COR_TEXTO)
label_pontos_x.grid(row=0, column=0, columnspan=1, pady=10)

label_pontos_o = tk.Label(janela, text="Jogador O: 0", font=FONTE_PLACAR, bg=COR_BG, fg=COR_TEXTO)
label_pontos_o.grid(row=0, column=2, columnspan=1, pady=10)

# 🎮 Tabuleiro do Jogo (linha 1)
for i in range(3):
    linha = []
    for j in range(3):
        btn = tk.Button(
            janela,
            text="",
            font=FONTE_JOGO,
            width=5,
            height=2,
            bg=COR_TABULEIRO,
            fg=COR_TEXTO,
            command=lambda i=i, j=j: jogar(i, j)
        )
        btn.grid(row=i+1, column=j, padx=5, pady=5)
        linha.append(btn)
    botoes.append(linha)

# ♻️ Botões de Controle (linha 4)
botao_reiniciar = tk.Button(janela, text="Reiniciar Partida", font=FONTE_PLACAR, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command=reiniciar_tabuleiro)
botao_reiniciar.grid(row=4, column=0, pady=20)

botao_zerar = tk.Button(janela, text="Zerar Placar", font=FONTE_PLACAR, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command=zerar_placar)
botao_zerar.grid(row=4, column=1, pady=20)

botao_creditos = tk.Button(janela, text="Créditos", font=FONTE_PLACAR, bg=COR_BOTAO, fg=COR_BOTAO_TEXTO, command=mostrar_creditos)
botao_creditos.grid(row=4, column=2, pady=20)

# Inicia o loop da interface
janela.mainloop()