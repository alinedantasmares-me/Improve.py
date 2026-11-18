import random
import streamlit as st

st.set_page_config(page_title="Improve.py", page_icon="📚")

EXERCICIOS = [
    {
        "codigo": "print(2 + 3)",
        "resposta": "5",
    },
    {
        "codigo": "print('casa'.upper())",
        "resposta": "CASA",
    },
    {
        "codigo": "x = 4\nprint(x * 2)",
        "resposta": "8",
    },
    {
        "codigo": "print(len('uva'))",
        "resposta": "3",
    },
    {
        "codigo": """def contar_vogais(texto):
    total = 0
    for letra in texto:
        if letra in 'aeiou':
            total += 1
    return total

print(contar_vogais('programacao'))""",
        "resposta": "5",
    },
    {
        "codigo": """x = 10

def dobrar(x):
    x = x * 2
    return x

dobrar(x)
print(x)""",
        "resposta": "10",
    },
    {
        "codigo": """a = [1, 2, 3]
b = a
b.append(4)
print(len(a))""",
        "resposta": "4",
    },
    {   "codigo": """numeros = [1, 2, 3, 4, 5]
k = 2

rotacionada = numeros[-k:] + numeros[:-k]
print(rotacionada)""",
        "resposta": "[4, 5, 1, 2, 3]"
    },
    {   "codigo": """def primeiro_par(numeros):
    for n in numeros:
        if n % 2 == 0:
            return n
    return -1

print(primeiro_par([3, 7, 8, 10]), primeiro_par([1, 5]))""",
        "resposta": "8 -1",
    },
    {
        "codigo": """def classificar(nota):
    if nota >= 5:
        return 'recuperacao'
    elif nota >= 7:
        return 'aprovado'
    else:
        return 'reprovado'

print(classificar(8))""",
        "resposta": "recuperacao",
    },
     {
        "codigo": """palavras = ['sol', 'lua', 'sol', 'mar', 'sol']
contagem = {}

for p in palavras:
    contagem[p] = contagem.get(p, 0) + 1

print(contagem['sol'], len(contagem))""",
        "resposta": "3 3",
    },
    {
        "codigo": """n = 10
passos = 0

while n > 1:
    n = n // 2
    passos += 1

print(passos)""",
        "resposta": "3",
    },
    {
        "codigo": """n = 6
fatorial = 1

for i in range(1, n + 1):
    fatorial *= i
print(f"{n}! = {fatorial}")""",
        "resposta": "6! = 720",
    },
        
]



def atualizar_nivel(nivel, acertos, erros):
    if acertos >= 2 and nivel < 5:
        return nivel + 1
    if erros >= 2 and nivel > 1:
        return nivel - 1
    return nivel



if "nivel" not in st.session_state:
    st.session_state.nivel = 1
    st.session_state.acertos_seguidos = 0
    st.session_state.erros_seguidos = 0
    st.session_state.total_respondidas = 0
    st.session_state.total_acertos = 0




menu = st.sidebar.radio("Menu", ["Início", "Exercícios", "Progresso"])

if menu == "Início":
    st.title("Bem-Vindo!")
    st.write("Este site ajuda você a descobrir o seu nível e melhorar suas habilidades em programação.")
elif menu == "Exercícios":
    st.title("Exercícios")

    if "atual" not in st.session_state:
        st.session_state.atual = random.choice(EXERCICIOS)
        st.session_state.respondida = False

    ex = st.session_state.atual
    st.subheader("O que este código imprime?")
    st.code(ex["codigo"], language="python")
    
    with st.form("form_resposta", clear_on_submit=True):
        resposta = st.text_input("Sua resposta")
        verificar = st.form_submit_button("Verificar")

    if verificar and st.session_state.respondida:
        st.warning("Você já respondeu esta questão. Clique em Próxima questão.")

    elif verificar and resposta.strip() == "":
        st.warning("Digite uma resposta antes de verificar.")

    elif verificar:
        st.session_state.respondida = True
        st.session_state.total_respondidas += 1
        
        if resposta.replace(" ", "").lower() == ex["resposta"].replace(" ", "").lower():
            st.success("Acertou!")
            st.session_state.acertos_seguidos += 1
            st.session_state.erros_seguidos = 0
            st.session_state.total_acertos += 1
        else:
            st.error("Não foi dessa vez. A resposta era: " + ex["resposta"])
            st.session_state.erros_seguidos += 1
            st.session_state.acertos_seguidos = 0

        nivel_antigo = st.session_state.nivel

        st.session_state.nivel = atualizar_nivel(
            st.session_state.nivel,
            st.session_state.acertos_seguidos,
            st.session_state.erros_seguidos,
        )

        if st.session_state.nivel != nivel_antigo:
            st.session_state.acertos_seguidos = 0
            st.session_state.erros_seguidos = 0

            if st.session_state.nivel > nivel_antigo:
                st.balloons()
                st.info("Você subiu para o nível " + str(st.session_state.nivel) + "!")
            else:
                st.info("Você desceu para o nível " + str(st.session_state.nivel) + ".")

    if st.session_state.respondida:
        if st.button("Próxima questão"):
            nova = random.choice(EXERCICIOS)
            while nova == ex:
                nova = random.choice(EXERCICIOS)
            st.session_state.atual = nova
            st.session_state.respondida = False
            st.rerun()
            
    st.caption("Nível atual: " + str(st.session_state.nivel))
            
elif menu == "Progresso":
    st.title("Progresso")

    st.subheader("Nível " + str(st.session_state.nivel) + " de 5")
    fracao = (st.session_state.nivel - 1) / 4
    st.progress(fracao, text=str(round(fracao * 100)) + "% do caminho até o nível máximo")

    col1, col2, col3 = st.columns(3)
    col1.metric("Respondidas", st.session_state.total_respondidas)
    col2.metric("Acertos", st.session_state.total_acertos)

    if st.session_state.total_respondidas > 0:
        taxa = st.session_state.total_acertos / st.session_state.total_respondidas * 100
        col3.metric("Aproveitamento", str(round(taxa)) + "%")
    else:
        col3.metric("Aproveitamento", "-")

    st.write("Acertos seguidos: " + str(st.session_state.acertos_seguidos) + " (2 sobem o nível)")
    st.write("Erros seguidos: " + str(st.session_state.erros_seguidos) + " (2 descem o nível)")
    

