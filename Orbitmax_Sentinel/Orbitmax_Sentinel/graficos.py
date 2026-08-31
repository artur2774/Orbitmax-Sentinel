import matplotlib.pyplot as plt
import numpy as np


def grafico_desmatamento(d0, k, anos):

    t = np.arange(0, anos + 1)

    y = d0 * np.exp(k * t)

    plt.plot(t, y)
    plt.title("Projeção do Desmatamento")
    plt.xlabel("Tempo")
    plt.ylabel("Área")
    plt.grid()
    plt.show()


def grafico_queimadas(a, b, c):

    t = np.linspace(0, 24, 500)

    y = a * np.sin(b*t) + c

    plt.plot(t, y)
    plt.title("Sazonalidade das Queimadas")
    plt.grid()
    plt.show()


def grafico_logaritmico(a, b):

    x = np.linspace(0.1, 20, 500)

    y = a * np.log(x) + b

    plt.plot(x, y)
    plt.title("Eficiência do Monitoramento")
    plt.grid()
    plt.show()


def grafico_polinomial(a, b, c):

    x = np.linspace(-20, 20, 500)

    y = a*x**2 + b*x + c

    plt.plot(x, y)
    plt.title("Evolução de Áreas Afetadas")
    plt.grid()
    plt.show()