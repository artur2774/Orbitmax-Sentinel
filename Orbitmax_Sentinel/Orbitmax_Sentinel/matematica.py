import math


# ==========================
# EXPONENCIAL
# ==========================

def desmatamento(d0, k, t):

    #d0 = area inicial desmatada
    #k = taxa de desmatamento anual
    #t = quantidade de anos da projecao

    resultado = d0 * math.exp(k * t)

    return {
        "funcao": f"{d0}e^({k}t)",
        "dominio": "R",
        "imagem": "(0,+∞)",
        "comportamento": "Crescente",
        "resultado": resultado
    }


# ==========================
# TRIGONOMÉTRICA
# ==========================

def queimadas(a, b, c):

    #a = variacao maxima das queimadas
    #b = frequencia do ciclo (normalmente 0,52 = 12 meses)
    #c = media anual de focos

    periodo = (2 * math.pi) / abs(b)

    return {
        "funcao": f"{a}sen({b}t)+{c}",
        "dominio": "R",
        "amplitude": a,
        "periodo": periodo,
        "imagem": (c - a, c + a)
    }


# ==========================
# LOGARÍTMICA
# ==========================

def eficiencia(a, b):

    #a = quantidade de sensores ativos
    #b = valor inicial da eficiencia

    return {
        "funcao": f"{a}ln(x)+{b}",
        "dominio": "x > 0",
        "imagem": "R",
        "assintota": "x = 0",
        "comportamento": "Crescente"
    }


# ==========================
# POLINOMIAL
# ==========================

def areas_afetadas(a, b, c):

    #a = intensidade da aceleracao do impacto
    #b = tendencia inicial
    #c = impacto inicial

    delta = b**2 - 4*a*c

    xv = -b/(2*a)
    yv = -(delta)/(4*a)

    dados = {
        "funcao": f"{a}x² + {b}x + {c}",
        "dominio": "R",
        "delta": delta,
        "vertice": (xv, yv)
    }

    if a > 0:
        dados["concavidade"] = "Para cima"
        dados["imagem"] = f"y ≥ {yv:.2f}"

    else:
        dados["concavidade"] = "Para baixo"
        dados["imagem"] = f"y ≤ {yv:.2f}"

    if delta >= 0:

        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)

        dados["raizes"] = (x1, x2)

    return dados