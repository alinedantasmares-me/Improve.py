# Avaliação das dicas da IA.
# Para cada questão do site, envia à IA uma resposta errada típica de iniciante
# (o mesmo pedido que o site faz) e salva a dica num arquivo CSV para análise.
# Rode na pasta do projeto, com a chave em .streamlit/secrets.toml:
#     py avaliar_dicas.py
# O CSV é salvo depois de cada questão. Se o script parar no meio,
# rode de novo: ele pula as questões que já deram certo e continua.

import ast
import csv
import os
import time

from google import genai

MODELO_IA = "gemini-3.5-flash"  # o mesmo modelo do site

# Uma resposta errada comum para cada questão, na mesma ordem da lista EXERCICIOS
RESPOSTAS_ERRADAS = [
    "2 + 3", "4", "20", "14",            # Nível 1: contas
    "5", "3", "3.5", "4.5",              # Nível 2: divisão e resto
    "uva", "casa", "a", "m",             # Nível 3: textos
    "menor", "fora", "par", "aprovado",  # Nível 4: decisões
    "2", "10", "5", "720",               # Nível 5: repetição e funções
]


def ler_exercicios():
    # Lê a lista EXERCICIOS de dentro do meu_site.py, sem abrir o site
    arvore = ast.parse(open("meu_site.py", encoding="utf-8").read())
    for item in arvore.body:
        if isinstance(item, ast.Assign) and item.targets[0].id == "EXERCICIOS":
            return ast.literal_eval(item.value)


def ler_chave():
    # Pega a chave da linha GEMINI_API_KEY = "..." do arquivo de segredos
    for linha in open(".streamlit/secrets.toml", encoding="utf-8"):
        if linha.startswith("GEMINI_API_KEY"):
            return linha.split('"')[1]


def montar_pedido(ex, resposta_aluno):
    # O mesmo texto que o site manda para a IA
    return (
        "Você é um tutor de Python para iniciantes.\n"
        "Código:\n" + ex["codigo"] + "\n"
        "Saída correta: " + ex["resposta"] + "\n"
        "O aluno respondeu: " + resposta_aluno + "\n"
        "Em no máximo duas frases, em português simples, explique o que o aluno "
        "pode ter confundido. Não diga a saída correta."
    )


ARQUIVO = "avaliacao_dicas.csv"


def salvar(linhas):
    # Grava todas as linhas no CSV (separado por ; para o Excel em português)
    with open(ARQUIVO, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(linhas[0].keys()), delimiter=";")
        escritor.writeheader()
        escritor.writerows(linhas)


# Se já existe um CSV de uma rodada anterior, aproveita as questões que deram certo
linhas = []
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, encoding="utf-8-sig") as arquivo:
        for linha in csv.DictReader(arquivo, delimiter=";"):
            if not linha["dica_ia"].startswith("ERRO"):
                linhas.append(linha)
feitas = [int(linha["questao"]) for linha in linhas]

exercicios = ler_exercicios()
# timeout: desiste de um pedido depois de 60 segundos (60000 milissegundos)
cliente = genai.Client(api_key=ler_chave(), http_options={"timeout": 60000})

for i, ex in enumerate(exercicios):
    if i + 1 in feitas:
        continue  # essa questão já foi feita numa rodada anterior

    errada = RESPOSTAS_ERRADAS[i]
    inicio = time.time()
    try:
        retorno = cliente.models.generate_content(model=MODELO_IA, contents=montar_pedido(ex, errada))
        dica = retorno.text.strip()
    except Exception as erro:
        dica = "ERRO: " + str(erro)
    segundos = round(time.time() - inicio, 1)

    # Limite do plano gratuito atingido: para aqui, o que já foi feito está salvo
    if "429" in dica or "RESOURCE_EXHAUSTED" in dica:
        print("Limite de pedidos do plano gratuito atingido na questão", i + 1)
        print("O que já foi feito está salvo. Tente de novo mais tarde.")
        break

    # Mesma conferência do site: a dica contém a resposta certa?
    revelou = len(ex["resposta"]) >= 3 and ex["resposta"].lower() in dica.lower()

    linhas.append({
        "questao": i + 1,
        "nivel": ex["nivel"],
        "codigo": ex["codigo"].replace("\n", " | "),
        "resposta_certa": ex["resposta"],
        "resposta_errada": errada,
        "dica_ia": dica,
        "revelou_resposta": "sim" if revelou else "não",
        "tempo_s": segundos,
        "ajuda (preencher sim/não)": "",
    })
    linhas.sort(key=lambda linha: int(linha["questao"]))
    salvar(linhas)  # salva depois de cada questão
    print("Questão", i + 1, "pronta,", segundos, "s")
    time.sleep(2)  # pausa para não passar do limite de pedidos do plano gratuito

# Resumo do que está no CSV
boas = [linha for linha in linhas if not linha["dica_ia"].startswith("ERRO")]
print()
print("Dicas geradas:", len(boas), "de", len(exercicios))
if boas:
    reveladas = [linha for linha in boas if linha["revelou_resposta"] == "sim"]
    tempos = [float(linha["tempo_s"]) for linha in boas]
    print("Dicas que revelaram a resposta:", len(reveladas))
    print("Tempo médio por dica:", round(sum(tempos) / len(tempos), 1), "s")
print("Resultados salvos em", ARQUIVO)
