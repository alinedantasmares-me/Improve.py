# Improve.py

Site para iniciantes praticarem a leitura de código Python. O aluno vê um código curto, escreve o que ele imprime e o site diz na hora se acertou; em caso de erro, dá dicas e novas tentativas antes de mostrar a resposta. O nível do aluno sobe ou desce conforme o desempenho, e cada nível tem um tema.

Projeto da disciplina de Algoritmos e Programação de Computadores (APC), feito por Aline Dantas Mares.

## O problema

Quem está começando a programar costuma ler um código sem ter certeza do que ele faz. O juiz automático do Aprender 3, usado nas aulas, mostra que o aluno errou, mas não mostra a resposta certa nem o porquê. Além disso, os exercícios são iguais para todos, sem acompanhar o ritmo de cada um.

## Funcionalidades

- **Três páginas** num menu lateral: Início, Exercícios e Progresso.
- **Correção na hora**, ignorando espaços e letras maiúsculas.
- **Cinco níveis com temas:** 1. Contas, 2. Divisão e resto, 3. Textos, 4. Decisões (`if`), 5. Repetição e funções. O site sorteia questões do nível do aluno.
- **Regra do nível:** 2 acertos seguidos sobem um nível; 2 erros seguidos descem. Para o nível, vale a primeira tentativa.
- **Até três tentativas por questão:**
  - antes de responder, o aluno pode pedir uma dica sobre o assunto;
  - depois de errar, recebe uma dica gerada por IA sobre o erro dele e tenta de novo;
  - depois do terceiro erro, vê a resposta certa.
- **Sem repetição:** o aluno só vê de novo uma questão depois de passar por todas as do nível.
- **Conclusão da trilha:** 3 acertos seguidos no nível 5 abrem uma tela de conclusão com fogos de artifício.
- **Página de Progresso:** nível, barra de progresso, questões respondidas, acertos, aproveitamento e a trilha dos níveis.
- **Interface própria:** menu com botões, cartão com o nível na barra lateral e cores definidas em `.streamlit/config.toml`.

## Como rodar

Requer Python 3.9 ou mais novo.

1. Instale as bibliotecas:

   ```
   py -m pip install -r requirements.txt
   ```

2. (Opcional, para as dicas com IA) Crie uma chave gratuita da API do Gemini no Google AI Studio. Na pasta do projeto, crie a pasta `.streamlit` e, dentro dela, o arquivo `secrets.toml` com:

   ```
   GEMINI_API_KEY = "sua-chave-aqui"
   ```

   Sem a chave, o site funciona normalmente e usa as dicas escritas à mão.

3. Rode o site:

   ```
   py -m streamlit run meu_site.py
   ```

   No Linux ou no Mac, use `python3` no lugar de `py`.

## Estrutura do código

Tudo fica em `meu_site.py`, nesta ordem:

| Parte | O que faz |
| --- | --- |
| `EXERCICIOS` | Lista das 20 questões, 4 por nível, com resposta e duas dicas cada |
| `TEMAS` | Nome do tema de cada nível |
| `atualizar_nivel` | Regra de subir e descer de nível |
| `st.session_state` | Memória do site: nível, contadores e totais |
| `sortear_questao` | Sorteia uma questão do nível do aluno, sem repetir a anterior |
| `carregar_questao` | Prepara uma questão nova (zera tentativas e dica) |
| `registrar_resultado` | Atualiza totais, contadores e nível na primeira tentativa |
| `gerar_dica_ia` | Pede à IA uma dica sobre o erro; se falhar ou revelar a resposta, usa a dica escrita |
| `mostrar_fogos` | Mostra a animação de fogos de artifício na conclusão da trilha |
| `ir_para` e `recomecar` | Trocam a página aberta e apagam o progresso para recomeçar |
| Páginas | Início, Exercícios e Progresso |

O arquivo `teste.py` testa a regra do nível sozinha, sem abrir o site:

```
py teste.py
```

O arquivo `avaliar_dicas.py` refaz a avaliação das dicas da IA (precisa da chave da API) e salva o resultado em `avaliacao_dicas.csv`:

```
py avaliar_dicas.py
```

## Verificação e avaliação

**Verificação técnica**

- A regra do nível foi testada em 5 situações (`teste.py`): 5 de 5 corretas.
- O código de cada uma das 20 questões foi executado para conferir a resposta cadastrada: 20 de 20 corretas.
- O site foi testado com uso simulado: subir do nível 1 ao 5, três tentativas, resposta vazia, envio repetido e sorteio sem repetição.

**Teste informal de uso:** uma pessoa usou o site e apontou questões repetidas e a falta de um encerramento. Os dois problemas foram corrigidos.

**Avaliação das dicas da IA:** o script `avaliar_dicas.py` enviou à IA, para cada questão, uma resposta errada típica de iniciante, com o mesmo pedido que o site faz, e salvou as dicas em `avaliacao_dicas.csv`. A utilidade de cada dica foi avaliada manualmente pela autora.

| Medida | Resultado |
| --- | --- |
| Dicas geradas com sucesso | 20 de 20 |
| Dicas que revelaram a resposta (verificação automática) | 0 de 20 |
| Dicas consideradas úteis | 17 de 20 |
| Tempo de resposta da IA | mediana de 6,2 s (de 3,4 s a 33,1 s) |

As dicas das questões 15 e 16 (`if`/`else`) quase entregaram a resposta, porque só existem duas saídas possíveis, e a da questão 17 estava correta, mas confusa.

**Limitação:** o experimento com alunos previsto na especificação (dois grupos, pré-teste e pós-teste) não foi realizado; por isso, o efeito do site na aprendizagem ainda não foi medido.

## Uso de IA Generativa

**No site:** as dicas depois do erro são geradas pela API do Gemini (Google), sempre com o aviso "pode conter erros". A IA recebe apenas o código da questão, a resposta certa e a resposta do aluno; nenhum dado pessoal é enviado. A IA só é chamada quando o aluno erra.

**No desenvolvimento:** usei o Claude (Anthropic) como tutor, para explicar conceitos, dividir o projeto em partes e revisar o código. Todo o código foi revisado, testado e adaptado por mim, que assumo a responsabilidade pelo projeto.