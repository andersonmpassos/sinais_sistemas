import matplotlib.pyplot as plt
import numpy as np

# Definindo o intervalo de plotagem  n: -30 <= n <= 30
n = np.arange(-30, 31)

# --- Geração dos Sinais ---

# a) Amostra unitária δ[n]
# Retorna 1 onde n == 0, e 0 caso contrário
delta = np.where(n == 0, 1.0, 0.0)

# b) Degrau unitário u[n]
# Retorna 1 onde n >= 0, e 0 caso contrário
u = np.where(n >= 0, 1.0, 0.0)

# c) Sinal exponencial real x[n] = (0.75)^n
x_exp = 0.75**n

# d) Sequência sinusoidal x[n] = 4 * cos(2π * 0.6 * n + π/6)
x_cos = 4 * np.cos(2 * np.pi * 0.6 * n + np.pi / 6)


# --- Plotagem dos Gráficos ---

# Configura a figura com 4 subplots (2 linhas, 2 colunas)
plt.figure(figsize=(14, 10))

# Plot a) Amostra unitária
plt.subplot(2, 2, 1)
plt.stem(n, delta, linefmt="b-", markerfmt="bo", basefmt="r-")
plt.title("a) Amostra Unitária $\delta[n]$")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot b) Degrau unitário
plt.subplot(2, 2, 2)
plt.stem(n, u, linefmt="g-", markerfmt="go", basefmt="r-")
plt.title("b) Degrau Unitário $u[n]$")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot c) Sinal exponencial real
plt.subplot(2, 2, 3)
plt.stem(n, x_exp, linefmt="m-", markerfmt="mo", basefmt="r-")
plt.title("c) Sinal Exponencial Real $x[n] = (0.75)^n$")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot d) Sequência sinusoidal
plt.subplot(2, 2, 4)
plt.stem(n, x_cos, linefmt="c-", markerfmt="co", basefmt="r-")
plt.title("d) Sequência Sinusoidal $x[n] = 4 \cos(2\pi(0.6)n + \pi/6)$")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid(True)

# Ajusta o espaçamento entre os gráficos para não sobrepor os títulos
plt.tight_layout()

# Exibe o gráfico na tela
plt.show()