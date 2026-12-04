# Improve.py: site para praticar a leitura de código Python.
# O aluno vê um código, diz o que ele imprime e o site corrige na hora.
# O nível (de 1 a 5) sobe com 2 acertos seguidos e desce com 2 erros seguidos.
# Autora: Aline Dantas Mares. Projeto da disciplina de APC.

import random            # para sortear as questões
import streamlit as st   # para transformar o código Python em site
import streamlit.components.v1 as components  # para os fogos de artifício

# Título e ícone da aba do navegador (precisa ser o primeiro comando do Streamlit)
st.set_page_config(page_title="Improve.py", page_icon="📚")

# Lista de questões. Cada questão é um dicionário com:
#   nivel:    de 1 a 5, decide em qual nível ela aparece
#   codigo:   o código mostrado ao aluno
#   resposta: o que o código imprime (conferido rodando o código)
#   dica:     dica opcional, antes de responder (lembra a regra do assunto)
#   dica2:    dica depois do erro, usada quando a IA não responde
EXERCICIOS = [
    # Nível 1: Contas
    {
        "nivel": 1,
        "codigo": "print(2 + 3)",
        "resposta": "5",
        "dica": "O print mostra na tela o resultado do que está dentro dos parênteses.",
        "dica2": "Não precisa digitar o print nem os parênteses: só o que aparece na tela.",
    },
    {
        "nivel": 1,
        "codigo": "x = 4\nprint(x * 2)",
        "resposta": "8",
        "dica": "A variável x guarda um valor, e o * é a multiplicação.",
        "dica2": "Troque o x pelo valor que ele guarda e faça a conta.",
    },
    {
        "nivel": 1,
        "codigo": "print(2 + 3 * 4)",
        "resposta": "14",
        "dica": "No Python, como na matemática, a multiplicação é feita antes da soma.",
        "dica2": "Faça primeiro 3 * 4 e só depois some o 2.",
    },
    {
        "nivel": 1,
        "codigo": "print((2 + 3) * 4)",
        "resposta": "20",
        "dica": "Os parênteses mudam a ordem: o que está dentro deles é feito primeiro.",
        "dica2": "Resolva primeiro 2 + 3 e depois multiplique por 4.",
    },

    # Nível 2: Divisão e resto
    {
        "nivel": 2,
        "codigo": "print(10 / 2)",
        "resposta": "5.0",
        "dica": "Em Python, a divisão com / sempre dá um número com casa decimal, mesmo quando a conta é exata.",
        "dica2": "Pense no resultado da divisão e lembre como o Python escreve números com casa decimal.",
    },
    {
        "nivel": 2,
        "codigo": "print(7 / 2)",
        "resposta": "3.5",
        "dica": "Em Python, a divisão com / sempre dá um número com casa decimal.",
        "dica2": "7 não divide exatamente por 2: o resultado tem parte decimal.",
    },
    {
        "nivel": 2,
        "codigo": "print(7 % 2)",
        "resposta": "1",
        "dica": "O % não é porcentagem: ele dá o resto da divisão.",
        "dica2": "Divida 7 por 2 em números inteiros. Quanto sobra?",
    },
    {
        "nivel": 2,
        "codigo": "print(9 // 2)",
        "resposta": "4",
        "dica": "O // faz a divisão e joga fora a parte decimal.",
        "dica2": "Divida 9 por 2 e fique só com a parte inteira.",
    },

    # Nível 3: Textos
    {
        "nivel": 3,
        "codigo": "print(len('uva'))",
        "resposta": "3",
        "dica": "len conta quantos caracteres o texto tem.",
        "dica2": "Conte as letras da palavra entre aspas, uma por uma.",
    },
    {
        "nivel": 3,
        "codigo": "print('casa'.upper())",
        "resposta": "CASA",
        "dica": "upper vem de uppercase, que em inglês quer dizer letra maiúscula.",
        "dica2": "A palavra continua a mesma, só muda o tamanho das letras.",
    },
    {
        "nivel": 3,
        "codigo": "nome = 'maria'\nprint(nome[0])",
        "resposta": "m",
        "dica": "Os colchetes pegam uma letra pela posição, e a contagem começa no zero.",
        "dica2": "Se a contagem começa no zero, qual letra está na posição 0?",
    },
    {
        "nivel": 3,
        "codigo": "nome = 'maria'\nprint(nome[-1])",
        "resposta": "a",
        "dica": "Números negativos nos colchetes contam a partir do fim do texto.",
        "dica2": "-1 é a primeira posição contando de trás para frente.",
    },

    # Nível 4: Decisões (if)
    {
        "nivel": 4,
        "codigo": """idade = 18
if idade >= 18:
    print('adulto')
else:
    print('menor')""",
        "resposta": "adulto",
        "dica": "O if testa uma condição: se for verdadeira, roda o bloco de baixo; se for falsa, roda o do else.",
        "dica2": "Repare no sinal >=: ele quer dizer maior ou igual.",
    },
    {
        "nivel": 4,
        "codigo": """x = 4
if x > 2 and x < 10:
    print('dentro')
else:
    print('fora')""",
        "resposta": "dentro",
        "dica": "Com and, as duas condições precisam ser verdadeiras para o if rodar.",
        "dica2": "Teste as duas partes com x valendo 4: é maior que 2? E menor que 10?",
    },
    {
        "nivel": 4,
        "codigo": """n = 7
if n % 2 == 0:
    print('par')
else:
    print('impar')""",
        "resposta": "impar",
        "dica": "n % 2 dá o resto da divisão por 2. Número par tem resto 0.",
        "dica2": "Calcule o resto de 7 dividido por 2 e compare com 0.",
    },
    {
        "nivel": 4,
        "codigo": """nota = 6
if nota >= 7:
    print('aprovado')
else:
    print('recuperacao')""",
        "resposta": "recuperacao",
        "dica": "O if só roda o primeiro bloco se a condição for verdadeira.",
        "dica2": "Com a nota valendo 6, a condição nota >= 7 é verdadeira ou falsa?",
    },

    # Nível 5: Repetição e funções
    {
        "nivel": 5,
        "codigo": """total = 0
for i in range(3):
    total += 1
print(total)""",
        "resposta": "3",
        "dica": "range(3) gera três números: 0, 1 e 2. O for repete o bloco uma vez para cada um.",
        "dica2": "A cada volta, total ganha 1. Quantas voltas o for dá?",
    },
    {
        "nivel": 5,
        "codigo": """total = 0
for i in range(1, 4):
    total += i
print(total)""",
        "resposta": "6",
        "dica": "range(1, 4) começa no 1 e para antes do 4.",
        "dica2": "Escreva os valores que o i assume e some todos.",
    },
    {
        "nivel": 5,
        "codigo": """def dobro(n):
    return n * 2

print(dobro(5))""",
        "resposta": "10",
        "dica": "A função recebe um número e devolve o resultado com return.",
        "dica2": "Dentro da função, o n vale 5. O que o return devolve?",
    },
    {
        "nivel": 5,
        "codigo": """n = 6
fatorial = 1

for i in range(1, n + 1):
    fatorial *= i
print(f"{n}! = {fatorial}")""",
        "resposta": "6! = 720",
        "dica": "O fatorial multiplica todos os números de 1 até n.",
        "dica2": "Calcule 1 × 2 × 3 × 4 × 5 × 6 e repare no formato do texto do print.",
    },
]



# Nome do tema de cada nível.
TEMAS = {
    1: "Contas",
    2: "Divisão e resto",
    3: "Textos",
    4: "Decisões (if)",
    5: "Repetição e funções",
}


# Regra do nível: recebe o nível e os contadores e devolve o nível novo.
# Não mexe na tela, por isso pode ser testada sozinha (ver teste.py).
# Ícone de cada página do menu
ICONES = {
    "Início": "🏠",
    "Exercícios": "✏️",
    "Progresso": "📊",
}

# Animação de fogos de artifício (JavaScript), mostrada ao concluir a trilha.
# O script cria uma tela de desenho (canvas) do tamanho da janela, por cima de tudo,
# solta as explosões por alguns segundos e depois apaga a tela de desenho.
FOGOS_HTML = """
<script>
(function () {
  const c = document.createElement("canvas");
  c.style.cssText = "position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:999999";
  document.body.appendChild(c);
  const ctx = c.getContext("2d");
  c.width = window.innerWidth; c.height = window.innerHeight;
  const cores = ["#7C3AED", "#F59E0B", "#EC4899", "#22C55E", "#3B82F6", "#FDE68A"];
  let particulas = [];
  function explodir() {
    const x = Math.random() * c.width * 0.8 + c.width * 0.1;
    const y = Math.random() * c.height * 0.4 + c.height * 0.1;
    const cor = cores[Math.floor(Math.random() * cores.length)];
    for (let i = 0; i < 90; i++) {
      const ang = Math.random() * 2 * Math.PI, vel = Math.random() * 6 + 2;
      particulas.push({x: x, y: y, vx: Math.cos(ang) * vel, vy: Math.sin(ang) * vel, vida: 90, cor: cor});
    }
  }
  let quadro = 0;
  function animar() {
    ctx.clearRect(0, 0, c.width, c.height);
    if (quadro % 20 === 0 && quadro < 300) explodir();
    particulas = particulas.filter(p => p.vida > 0);
    for (const p of particulas) {
      p.x += p.vx; p.y += p.vy; p.vy += 0.08; p.vida -= 1;
      ctx.globalAlpha = p.vida / 90;
      ctx.fillStyle = p.cor;
      ctx.beginPath(); ctx.arc(p.x, p.y, 4, 0, 2 * Math.PI); ctx.fill();
    }
    quadro += 1;
    if (quadro < 420) requestAnimationFrame(animar); else c.remove();
  }
  animar();
})();
</script>
"""


def mostrar_fogos():
    # Nas versões novas do Streamlit, o script roda na própria página e cobre a tela toda.
    # Nas antigas, essa opção não existe; então os fogos aparecem dentro de uma caixa.
    try:
        st.html(FOGOS_HTML, unsafe_allow_javascript=True)
    except TypeError:
        components.html(FOGOS_HTML, height=350)


def atualizar_nivel(nivel, acertos, erros):
    if acertos >= 2 and nivel < 5:
        return nivel + 1
    if erros >= 2 and nivel > 1:
        return nivel - 1
    return nivel


# Memória do site (session_state): o Streamlit roda o arquivo inteiro a cada clique,
# então tudo que precisa ser lembrado fica aqui. Este bloco só roda na primeira vez.
if "nivel" not in st.session_state:
    st.session_state.nivel = 1
    st.session_state.acertos_seguidos = 0
    st.session_state.erros_seguidos = 0
    st.session_state.total_respondidas = 0
    st.session_state.total_acertos = 0
    st.session_state.vistas = []              # questões já vistas (para não repetir)
    st.session_state.concluiu = False         # mostra a tela de conclusão
    st.session_state.trilha_concluida = False  # fica marcado no Progresso


# Sorteia uma questão do nível pedido, diferente da que está na tela.
def sortear_questao(nivel, atual):
    # Monta uma lista só com as questões do nível
    opcoes = []
    for q in EXERCICIOS:
        if q["nivel"] == nivel:
            opcoes.append(q)

    # Tira as questões do nível que o aluno já viu
    novas = []
    for q in opcoes:
        if q["codigo"] not in st.session_state.vistas:
            novas.append(q)

    # Se já viu todas do nível, recomeça o ciclo desse nível (menos a atual)
    if len(novas) == 0:
        for q in opcoes:
            if q["codigo"] in st.session_state.vistas:
                st.session_state.vistas.remove(q["codigo"])
            if q != atual:
                novas.append(q)

    escolhida = random.choice(novas)
    st.session_state.vistas.append(escolhida["codigo"])
    return escolhida


def carregar_questao(atual):
    # Sorteia uma questão do nível do aluno e zera o que é de cada questão
    st.session_state.atual = sortear_questao(st.session_state.nivel, atual)
    st.session_state.respondida = False
    st.session_state.tentativas = 0
    st.session_state.viu_dica = False


def registrar_resultado(certo):
    # Atualiza totais, contadores e nível. Só é chamada na primeira tentativa.
    st.session_state.total_respondidas += 1

    if certo:
        st.session_state.acertos_seguidos += 1
        st.session_state.erros_seguidos = 0
        st.session_state.total_acertos += 1
    else:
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

    # Conclusão da trilha: 3 acertos seguidos no nível 5
    if st.session_state.nivel == 5 and st.session_state.acertos_seguidos >= 3:
        st.session_state.concluiu = True
        st.session_state.trilha_concluida = True


def ir_para(pagina):
    # Troca a página aberta. Usada pelos botões do menu e pelo "Começar a praticar".
    st.session_state.pagina = pagina


def recomecar():
    # Apaga toda a memória do site, como se o aluno abrisse pela primeira vez
    for chave in list(st.session_state.keys()):
        del st.session_state[chave]


# Modelo de IA usado nas dicas. Confira o nome no Google AI Studio.
MODELO_IA = "gemini-3.5-flash"


def gerar_dica_ia(ex, resposta_aluno):
    # Pede à IA uma dica sobre o erro do aluno, sem entregar a resposta.
    # Se der qualquer problema (sem internet, sem chave, resposta entregue),
    # o site usa a dica 2 escrita à mão.
    try:
        from google import genai

        cliente = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
        pedido = (
            "Você é um tutor de Python para iniciantes.\n"
            "Código:\n" + ex["codigo"] + "\n"
            "Saída correta: " + ex["resposta"] + "\n"
            "O aluno respondeu: " + resposta_aluno + "\n"
            "Em no máximo duas frases, em português simples, explique o que o aluno "
            "pode ter confundido. Não diga a saída correta."
        )
        retorno = cliente.models.generate_content(model=MODELO_IA, contents=pedido)
        texto = retorno.text.strip()

        # Conferência: se a IA entregou a resposta, usa a dica escrita
        if len(ex["resposta"]) >= 3 and ex["resposta"].lower() in texto.lower():
            return "Dica: " + ex["dica2"]

        return "Dica gerada por IA (pode conter erros): " + texto
    except Exception:
        return "Dica: " + ex["dica2"]


# Página aberta no momento (começa no Início)
if "pagina" not in st.session_state:
    st.session_state.pagina = "Início"

# ---------- Barra lateral ----------
st.sidebar.title("📚 Improve.py")
st.sidebar.write("")

# Menu: um botão grande para cada página. O da página aberta fica destacado (primary).
for pagina in ["Início", "Exercícios", "Progresso"]:
    if st.session_state.pagina == pagina:
        tipo = "primary"
    else:
        tipo = "secondary"
    st.sidebar.button(
        ICONES[pagina] + "  " + pagina,
        key="menu_" + pagina,
        type=tipo,
        use_container_width=True,
        on_click=ir_para,
        args=(pagina,),
    )

menu = st.session_state.pagina

# Cartão com o nível do aluno, sempre visível
st.sidebar.write("")
with st.sidebar.container(border=True):
    st.caption("Seu nível")
    st.subheader("Nível " + str(st.session_state.nivel))
    st.write(TEMAS[st.session_state.nivel])
    st.progress((st.session_state.nivel - 1) / 4)

# ---------- Página Início ----------
if menu == "Início":
    st.title("📚 Improve.py")
    st.write("Aprenda a ler código Python praticando: você vê um código, diz o que ele "
             "imprime e o site corrige na hora.")

    st.subheader("Como funciona")
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("**1. Leia o código**")
            st.write("Um código curto aparece na tela.")
    with col2:
        with st.container(border=True):
            st.markdown("**2. Responda**")
            st.write("Escreva o que ele vai imprimir.")
    with col3:
        with st.container(border=True):
            st.markdown("**3. Aprenda com o erro**")
            st.write("Errou? Ganhe uma dica e tente de novo.")

    st.subheader("Sua trilha")
    for n in range(1, 6):
        st.write("**Nível " + str(n) + "** · " + TEMAS[n])
    st.info("Acerte 2 seguidas para subir de nível. Errou 2 seguidas, você desce um. "
            "No nível 5, acerte 3 seguidas para concluir a trilha!")

    st.button("Começar a praticar", type="primary", on_click=ir_para, args=("Exercícios",))

# ---------- Página Exercícios ----------
elif menu == "Exercícios":
    st.title("✏️ Exercícios")

    # Tela de conclusão da trilha, com fogos de artifício
    if st.session_state.concluiu:
        st.header("🏆 Trilha concluída!")
        mostrar_fogos()
        st.success("Você acertou 3 seguidas no nível 5. Parabéns!")
        col1, col2 = st.columns(2)
        if col1.button("Continuar praticando"):
            st.session_state.concluiu = False
            st.session_state.acertos_seguidos = 0
            carregar_questao(st.session_state.atual)
            st.rerun()
        col2.button("Recomeçar do nível 1", on_click=recomecar)
        st.stop()  # não mostra a questão enquanto a tela de conclusão está aberta

    # Primeira questão, quando a página abre pela primeira vez
    if "atual" not in st.session_state:
        carregar_questao(None)

    ex = st.session_state.atual

    # Questão dentro de uma caixa, com o nível e o tema em cima
    with st.container(border=True):
        st.caption("Nível " + str(st.session_state.nivel) + " · " + TEMAS[st.session_state.nivel])
        st.subheader("O que este código imprime?")
        st.code(ex["codigo"], language="python")

    # Dica 1: opcional, antes de responder
    if not st.session_state.respondida:
        if st.button("Ver dica"):
            st.session_state.viu_dica = True
        if st.session_state.viu_dica:
            st.info("Dica: " + ex["dica"])

    # Formulário: permite enviar com Enter e limpa a caixa depois do envio
    with st.form("form_resposta", clear_on_submit=True):
        resposta = st.text_input("Sua resposta")
        verificar = st.form_submit_button("Verificar", type="primary")

    # Três situações ao enviar: questão já encerrada, resposta vazia ou resposta válida
    if verificar and st.session_state.respondida:
        st.warning("Você já respondeu esta questão. Clique em Próxima questão.")

    elif verificar and resposta.strip() == "":
        st.warning("Digite uma resposta antes de verificar.")

    elif verificar:
        st.session_state.tentativas += 1
        # Compara sem espaços e em minúsculas, para avaliar o raciocínio e não a digitação
        certo = resposta.replace(" ", "").lower() == ex["resposta"].replace(" ", "").lower()

        # Para o nível, só a primeira tentativa conta
        if st.session_state.tentativas == 1:
            registrar_resultado(certo)

        # O que o aluno vê, conforme a tentativa
        if certo:
            if st.session_state.tentativas == 1:
                st.success("Acertou!")
            else:
                st.success("Agora sim! Você acertou na tentativa " + str(st.session_state.tentativas) + ".")
            st.session_state.respondida = True
            if st.session_state.concluiu:
                st.rerun()  # vai direto para a tela de conclusão
        elif st.session_state.tentativas == 1:
            st.error("Ainda não. Tente de novo!")
            with st.spinner("Preparando uma dica..."):
                st.info(gerar_dica_ia(ex, resposta))
        elif st.session_state.tentativas == 2:
            st.error("Ainda não. Última chance!")
            with st.spinner("Preparando uma dica..."):
                st.info(gerar_dica_ia(ex, resposta))
        else:
            st.error("Não foi dessa vez. A resposta era: " + ex["resposta"])
            st.session_state.respondida = True

    # Botão de próxima questão: só aparece depois que a questão foi encerrada
    if st.session_state.respondida:
        if st.button("Próxima questão"):
            carregar_questao(ex)
            st.rerun()  # roda de novo para desenhar a questão nova


# ---------- Página Progresso ----------
elif menu == "Progresso":
    st.title("📊 Progresso")

    if st.session_state.trilha_concluida:
        st.success("🏆 Trilha concluída!")

    st.subheader("Nível " + str(st.session_state.nivel) + " de 5")
    # A barra mostra os degraus subidos: do nível 1 ao 5 são 4 degraus
    fracao = (st.session_state.nivel - 1) / 4
    st.progress(fracao, text=str(round(fracao * 100)) + "% do caminho até o nível máximo")

    col1, col2, col3 = st.columns(3)
    col1.metric("Respondidas", st.session_state.total_respondidas)
    col2.metric("Acertos", st.session_state.total_acertos)

    # Evita divisão por zero quando ainda não há respostas
    if st.session_state.total_respondidas > 0:
        taxa = st.session_state.total_acertos / st.session_state.total_respondidas * 100
        col3.metric("Aproveitamento", str(round(taxa)) + "%")
    else:
        col3.metric("Aproveitamento", "-")

    st.write("Acertos seguidos: " + str(st.session_state.acertos_seguidos) + " (2 sobem o nível)")
    st.write("Erros seguidos: " + str(st.session_state.erros_seguidos) + " (2 descem o nível)")

    # Trilha: ✅ níveis passados, ➡️ nível atual, ⬜ níveis que faltam
    st.subheader("Sua trilha")
    for n in range(1, 6):
        if n < st.session_state.nivel or st.session_state.trilha_concluida:
            marca = "✅"
        elif n == st.session_state.nivel:
            marca = "➡️"
        else:
            marca = "⬜"
        st.write(marca + " Nível " + str(n) + " · " + TEMAS[n])
