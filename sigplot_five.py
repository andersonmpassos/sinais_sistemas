import matplotlib.pyplot as plt
import numpy as np


# --- Definição do Sinal Base x[n] ---
def x_sinal(n):
    """Retorna o valor de x[n] conforme as condições:

    0 se n < 0
    n se 0 <= n <= 10
    0 se 11 <= n
    """
    # np.piecewise aplica condições vetorizadas sobre o array n
    condicoes = [
        n < 0,  # Condição 1
        (n >= 0) & (n <= 10),  # Condição 2
        n >= 11,  # Condição 3
    ]

    # Valores correspondentes a cada condição (0, o próprio n, e 0)
    funcoes = [0, lambda n: n, 0]

    return np.piecewise(n, condicoes, funcoes)


# --- Configuração do Intervalo de Tempo Discreto ---
# Definir o intervalo para visualização
# Escolhido aqui de -15 a 20
n = np.arange(-15, 21)

# --- Geração dos Sinais Transformados ---

# Sinal Original (para referência visual)
x_original = x_sinal(n)

# a) 2x[n - 5] : Deslocado 5 unidades para a direita e amplitude
# multiplicada por 2
sinal_a = 2 * x_sinal(n - 5)

# b) 5x[n - 7] : Deslocado 7 unidades para a direita e amplitude
# multiplicada por 5
sinal_b = 5 * x_sinal(n - 7)

# c) x[5 - n]  : Refletido no tempo (invertido) e deslocado
# de 5 unidades
sinal_c = x_sinal(5 - n)


# --- Estrutura de Plotagem dos Gráficos ---

# Cria uma figura com tamanho adequado para 4 subplots (2x2)
plt.figure(figsize=(14, 10))

# Subplot 1: Sinal Original x[n] (Apenas para referência)
plt.subplot(2, 2, 1)
plt.stem(n, x_original, linefmt="b-", markerfmt="bo", basefmt="r-")
plt.title("Sinal Original $x[n]$")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.xticks(np.arange(-15, 21, 5))  # Define marcações no eixo X de 5 em 5

# Subplot 2: Item a) 2x[n - 5]
plt.subplot(2, 2, 2)
plt.stem(n, sinal_a, linefmt="g-", markerfmt="go", basefmt="r-")
plt.title("a) $2x[n - 5]$ (Deslocado +5, Amp x2)")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.xticks(np.arange(-15, 21, 5))

# Subplot 3: Item b) 5x[n - 7]
plt.subplot(2, 2, 3)
plt.stem(n, sinal_b, linefmt="m-", markerfmt="mo", basefmt="r-")
plt.title("b) $5x[n - 7]$ (Deslocado +7, Amp x5)")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.xticks(np.arange(-15, 21, 5))

# Subplot 4: Item c) x[5 - n]
plt.subplot(2, 2, 4)
plt.stem(n, sinal_c, linefmt="c-", markerfmt="co", basefmt="r-")
plt.title("c) $x[5 - n]$ (Refletido e Deslocado)")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)
plt.xticks(np.arange(-15, 21, 5))

# Ajusta automaticamente o espaçamento para evitar sobreposição de textos
plt.tight_layout()

# Exibe a janela gráfica na tela
plt.show()