def mostrar_resultados(dados):

    print("\n===== RESULTADOS =====\n")

    for chave, valor in dados.items():

        print(f"{chave.upper()}: {valor}")