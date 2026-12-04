# Testes da regra do nível, sem abrir o site.
# Rode com: py teste.py
# A função abaixo é uma cópia da que está em meu_site.py.

def atualizar_nivel(nivel, acertos, erros):
    if acertos >= 2 and nivel < 5:
        return nivel + 1
    if erros >= 2 and nivel > 1:
        return nivel - 1
    return nivel


# Cada linha: (nível, acertos seguidos, erros seguidos, resultado esperado, o que testa)
CASOS = [
    (1, 2, 0, 2, "sobe normalmente"),
    (5, 2, 0, 5, "não passa do máximo"),
    (1, 0, 2, 1, "não desce do mínimo"),
    (3, 0, 2, 2, "desce normalmente"),
    (3, 1, 1, 3, "fica igual"),
]

for nivel, acertos, erros, esperado, descricao in CASOS:
    resultado = atualizar_nivel(nivel, acertos, erros)
    if resultado == esperado:
        print("OK   ", descricao)
    else:
        print("FALHA", descricao, "- esperado", esperado, "obtido", resultado)
