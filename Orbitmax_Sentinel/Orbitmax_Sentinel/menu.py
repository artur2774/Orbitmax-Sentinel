from matematica import *
from utils import *
from graficos import *


def executar():

    while True:

        print("""
============================
 ORBITMAX SENTINEL
============================

1 - Previsão de Desmatamento
2 - Análise de Queimadas
3 - Eficiência do Monitoramento
4 - Evolução de Áreas Afetadas
0 - Sair
""")

        opcao = input("Escolha: ")

        if opcao == "1":

            d0 = float(input("Área atual: "))
            k = float(input("Taxa (%): ")) / 100
            t = int(input("Anos: "))

            dados = desmatamento(d0, k, t)

            mostrar_resultados(dados)

            grafico_desmatamento(d0, k, t)

        elif opcao == "2":

            a = float(input("Amplitude: "))
            b = float(input("Coeficiente B: "))
            c = float(input("Deslocamento vertical: "))

            dados = queimadas(a, b, c)

            mostrar_resultados(dados)

            grafico_queimadas(a, b, c)

        elif opcao == "3":

            a = float(input("Coeficiente A: "))
            b = float(input("Coeficiente B: "))

            dados = eficiencia(a, b)

            mostrar_resultados(dados)

            grafico_logaritmico(a, b)

        elif opcao == "4":

            a = float(input("A: "))
            b = float(input("B: "))
            c = float(input("C: "))

            dados = areas_afetadas(a, b, c)

            mostrar_resultados(dados)

            grafico_polinomial(a, b, c)

        elif opcao == "0":

            break

        else:

            print("Opção inválida.")