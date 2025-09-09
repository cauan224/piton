import tkinter as tk
from tkinter import messagebox

# Cria a janela principal
janela = tk.Tk()
janela.title("Jogo da Velha")

# Variáveis
jogador_atual = "X"
tabuleiro = [["" for _ in range(3)] for _ in range(3)]

# Função para checar vitória
def checar_vitoria():
    # Linhas e colunas
    for i in range(3):
        if tabuleiro[i][0] == tabuleiro[i][1] == tabuleiro[i][2] != "":
            return True
        if tabuleiro[0][i] == tabuleiro[1][i] == tabuleiro[2][i] != "":
            return True
    # Diagonais
    if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] != "":
        return True
    if tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] != "":
        return True
    return False

# Função chamada ao clicar em um botão
def clique_botao(linha, coluna, botao):
    global jogador_atual
    if tabuleiro[linha][coluna] == "":
        tabuleiro[linha][coluna] = jogador_atual
        botao.config(text=jogador_atual)
        if checar_vitoria():
            messagebox.showinfo("Fim de Jogo", f"Jogador {jogador_atual} venceu!")
            janela.destroy()
        else:
            jogador_atual = "O" if jogador_atual == "X" else "X"

# Cria os botões do tabuleiro
for i in range(3):
    for j in range(3):
        botao = tk.Button(janela, text="", width=10, height=5,
                          command=lambda i=i, j=j, b=None: clique_botao(i, j, b))
        botao.grid(row=i, column=j)
        # Atualiza o lambda com o botão correto
        botao.config(command=lambda i=i, j=j, b=botao: clique_botao(i, j, b))

# Inicia a janela
janela.mainloop()
