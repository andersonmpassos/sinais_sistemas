# README

Este projeto contém três scripts em Python para visualização de sinais e propriedades de convolução em tempo discreto.

## Requisitos

- Python 3.8 ou superior
- `matplotlib`
- `numpy`

### Instalação das dependências

No CLI, execute:

```cli
pip install matplotlib numpy
```


## Scripts

### 1. `sigplot_four.py`

**O que faz:**
- Plota os seguintes sinais discretos:
  - Amostra unitária `δ[n]`
  - Degrau unitário `u[n]`
  - Sinal exponencial real `(0.75)^n`
  - Sequência sinusoidal `4 * cos(2π * 0.6 * n + π/6)`
- Exibe os 4 gráficos em um layout 2x2

**Como executar:**

```CLI
py sigplot_four.py
```


### 2. `sigplot_five.py`

**O que faz:**
- Define o sinal base `x[n]`
- Gera três transformações do sinal:
  - `2x[n - 5]`
  - `5x[n - 7]`
  - `x[5 - n]`
- Exibe os quatro gráficos em um layout 2x2

**Conteúdo visualizado:**
- Sinal original
- Deslocamento e amplificação
- Reflexão no tempo

**Como executar:**

```CLI
py sigplot_five.py
```

---

### 2. `sigplot_four.py`

**O que faz:**
- Plota os seguintes sinais discretos:
  - Amostra unitária `δ[n]`
  - Degrau unitário `u[n]`
  - Sinal exponencial real `(0.75)^n`
  - Sequência sinusoidal `4 * cos(2π * 0.6 * n + π/6)`
- Exibe os 4 gráficos em um layout 2x2

**Como executar:**

```CLI
py sigplot_four.py
```

---

### 3. `sigplot_six.py`

**O que faz:**
- Define sinais `x[n]`, `h[n]`, `h1[n]` e `h2[n]`
- Calcula convoluções para demonstrar:
  - Identidade
  - Atraso
  - Comutatividade
  - Associatividade
  - Distributividade
- Exibe os resultados em uma figura com vários subplots

**Como executar:**

```CLI
py sigplot_six.py
```

## Observações

- Os scripts foram escritos para uso em Python, apenas com as bibliotecas  `numpy` e `matplotlib`.
- O resultado principal é a abertura de uma janela gráfica com os plots.
- Se o Python não estiver no PATH, substitua `python` por `py` ou pelo caminho completo do interpretador.
