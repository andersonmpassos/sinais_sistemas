import matplotlib.pyplot as plt
import numpy as np

# --- 1. Definição do Domínio de Tempo Base ---
# Um intervalo de -30 a 30 ara visualização
n_base = np.arange(-30, 31)


# --- 2. Funções Auxiliares para os Sinais Básicos ---
def u(n):
    """Função Degrau Unitário u[n]"""
    return np.where(n >= 0, 1.0, 0.0)


def delta(n):
    """Função Impulso Unitário δ[n]"""
    return np.where(n == 0, 1.0, 0.0)


# --- 3. Construção das Sequências Originais ---
# x[n] = n * {u[n + 12] - u[n - 9]} -> Janela de n de -12 até 8
x = n_base * (u(n_base + 12) - u(n_base - 9))

# h[n] = (0.6)^n * {u[n] - u[n - 21]} -> Janela de n de 0 até 20
h = (0.6**n_base) * (u(n_base) - u(n_base - 21))

# h1[n] = cos(0.05*π*n) * {u[n] - u[n - 21]} -> Janela de n de 0 até 20
h1 = np.cos(0.05 * np.pi * n_base) * (u(n_base) - u(n_base - 21))

# h2[n] = 2δ[n + 3] + δ[n - 1] - 3δ[n - 5]
h2 = 2 * delta(n_base + 3) + delta(n_base - 1) - 3 * delta(n_base - 5)


# --- 4. Função para Convolução com Ajuste de Eixo Temporal ---
def convolucionar(sinal1, n1, sinal2, n2):
    """Realiza a convolução e calcula o novo vetor de tempo correto."""
    resultado = np.convolve(sinal1, sinal2, mode="full")
    # O novo início do tempo é a soma dos limites inferiores
    n_inicio = n1[0] + n2[0]
    # O novo fim do tempo é a soma dos limites superiores
    n_fim = n1[-1] + n2[-1]
    n_resultado = np.arange(n_inicio, n_fim + 1)
    return n_resultado, resultado


# --- 5. Verificação das Propriedades ---

# Propriedade 1: Identidade -> x[n] * δ[n] = x[n]
n_id, x_id = convolucionar(x, n_base, delta(n_base), n_base)

# Propriedade 2: Atraso -> x[n] * δ[n - n0] = x[n - n0] (Adotando n0 = 10)
n0 = 10
delta_atrasado = delta(n_base - n0)
n_atraso, x_atrasado = convolucionar(x, n_base, delta_atrasado, n_base)

# Propriedade 3: Comutativa -> x[n] * h[n] = h[n] * x[n]
n_conv1, x_v_h = convolucionar(x, n_base, h, n_base)
n_conv2, h_v_x = convolucionar(h, n_base, x, n_base)

# Propriedade 4: Associativa -> (x * h1) * h2 = x * (h1 * h2)
n_xh1, x_v_h1 = convolucionar(x, n_base, h1, n_base)
n_assoc_esq, assoc_esquerda = convolucionar(x_v_h1, n_xh1, h2, n_base)

n_h1h2, h1_v_h2 = convolucionar(h1, n_base, h2, n_base)
n_assoc_dir, assoc_direita = convolucionar(x, n_base, h1_v_h2, n_h1h2)

# Propriedade 5: Distributiva -> x * (h1 + h2) = (x * h1) + (x * h2)
h1_mais_h2 = h1 + h2
n_dist_esq, dist_esquerda = convolucionar(x, n_base, h1_mais_h2, n_base)

_, x_v_h2 = convolucionar(x, n_base, h2, n_base)
# Como x_v_h1 e x_v_h2 possuem o mesmo suporte temporal n_xh1, podemos somá-los direto:
dist_direita = x_v_h1 + x_v_h2


# --- 6. Plotagem dos Gráficos ---
plt.figure(figsize=(16, 22))

# --- PLOT 1: Identidade ---
plt.subplot(5, 2, 1)
plt.stem(n_base, x, linefmt="b-", markerfmt="bo", label="x[n] Original")
plt.title("Propriedade Identidade: Entrada x[n]")
plt.grid(True)
plt.legend()

plt.subplot(5, 2, 2)
plt.stem(n_id, x_id, linefmt="m-", markerfmt="mo", label="x[n] * δ[n]")
plt.title("Resultado da Identidade (idêntico ao original)")
plt.xlim([-30, 30])  # Limitando o eixo para comparar visualmente
plt.grid(True)
plt.legend()

# --- PLOT 2: Atraso ---
plt.subplot(5, 2, 3)
plt.stem(n_base, x, linefmt="b-", markerfmt="bo", label="x[n]")
plt.title("Propriedade do Atraso: Entrada x[n]")
plt.grid(True)
plt.legend()

plt.subplot(5, 2, 4)
plt.stem(
    n_atraso, x_atrasado, linefmt="g-", markerfmt="go", label="x[n] * δ[n-10]"
)
plt.title("Resultado com Atraso (Deslocado em +10)")
plt.xlim([-20, 40])
plt.grid(True)
plt.legend()

# --- PLOT 3: Comutativa ---
plt.subplot(5, 2, 5)
plt.stem(n_conv1, x_v_h, linefmt="b-", markerfmt="bo", label="x[n] * h[n]")
plt.title("Comutativa: Lado Esquerdo (x * h)")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

plt.subplot(5, 2, 6)
plt.stem(n_conv2, h_v_x, linefmt="r--", markerfmt="rx", label="h[n] * x[n]")
plt.title("Comutativa: Lado Direito (h * x)")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

# --- PLOT 4: Associativa ---
plt.subplot(5, 2, 7)
plt.stem(
    n_assoc_esq,
    assoc_esquerda,
    linefmt="b-",
    markerfmt="bo",
    label="(x * h1) * h2",
)
plt.title("Associativa: Lado Esquerdo (x * h1) * h2")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

plt.subplot(5, 2, 8)
plt.stem(
    n_assoc_dir,
    assoc_direita,
    linefmt="r--",
    markerfmt="rx",
    label="x * (h1 * h2)",
)
plt.title("Associativa: Lado Direito x * (h1 * h2)")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

# --- PLOT 5: Distributiva ---
plt.subplot(5, 2, 9)
plt.stem(
    n_dist_esq,
    dist_esquerda,
    linefmt="b-",
    markerfmt="bo",
    label="x * (h1 + h2)",
)
plt.title("Distributiva: Lado Esquerdo x * (h1 + h2)")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

plt.subplot(5, 2, 10)
plt.stem(
    n_xh1,
    dist_direita,
    linefmt="r--",
    markerfmt="rx",
    label="(x * h1) + (x * h2)",
)
plt.title("Distributiva: Lado Direito (x * h1) + (x * h2)")
plt.xlim([-20, 60])
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()