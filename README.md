\# Improve.py



Site para iniciantes praticarem a leitura de código Python. O aluno vê um código curto, escreve o que ele imprime e o site corrige na hora. O nível do aluno sobe ou desce conforme o desempenho, e cada nível tem um tema.



Projeto da disciplina de Algoritmos e Programação de Computadores (APC), feito por Aline Dantas Mares.



\## O problema



Quem está começando a programar costuma ler um código sem ter certeza do que ele faz. O sistema usado nas aulas mostra que o aluno errou, mas não mostra a resposta certa nem o porquê. Além disso, os exercícios são iguais para todos, sem acompanhar o ritmo de cada um.



\## Funcionalidades



\- \*\*Três páginas\*\* num menu lateral: Início, Exercícios e Progresso.

\- \*\*Correção na hora\*\*, ignorando espaços e letras maiúsculas.

\- \*\*Cinco níveis com temas:\*\* 1. Contas, 2. Divisão e resto, 3. Textos, 4. Decisões (`if`), 5. Repetição e funções. O site sorteia questões do nível do aluno.

\- \*\*Regra do nível:\*\* 2 acertos seguidos sobem um nível; 2 erros seguidos descem. Para o nível, vale a primeira tentativa.

\- \*\*Até três tentativas por questão:\*\*

&#x20; - antes de responder, o aluno pode pedir uma dica sobre o assunto;

&#x20; - depois de errar, recebe uma dica gerada por IA sobre o erro dele e tenta de novo;

&#x20; - depois do terceiro erro, vê a resposta certa.

\- \*\*Página de Progresso:\*\* nível, barra de progresso, questões respondidas, acertos e aproveitamento.



\## Como rodar



Requer Python 3.9 ou mais novo.



1\. Instale as bibliotecas:



&#x20;  ```

&#x20;  py -m pip install -r requirements.txt

&#x20;  ```



2\. (Opcional, para as dicas com IA) Crie uma chave gratuita da API do Gemini no Google AI Studio. Na pasta do projeto, crie a pasta `.streamlit` e, dentro dela, o arquivo `secrets.toml` com:



&#x20;  ```

&#x20;  GEMINI\_API\_KEY = "sua-chave-aqui"

&#x20;  ```



&#x20;  Sem a chave, o site funciona normalmente e usa as dicas escritas à mão.



3\. Rode o site:



&#x20;  ```

&#x20;  py -m streamlit run meu\_site.py

&#x20;  ```



&#x20;  No Linux ou no Mac, use `python3` no lugar de `py`.



\## Estrutura do código



Tudo fica em `meu\_site.py`, nesta ordem:



| Parte | O que faz |

| --- | --- |

| `EXERCICIOS` | Lista das 20 questões, 4 por nível, com resposta e duas dicas cada |

| `TEMAS` | Nome do tema de cada nível |

| `atualizar\_nivel` | Regra de subir e descer de nível |

| `st.session\_state` | Memória do site: nível, contadores e totais |

| `sortear\_questao` | Sorteia uma questão do nível do aluno, sem repetir a anterior |

| `carregar\_questao` | Prepara uma questão nova (zera tentativas e dica) |

| `registrar\_resultado` | Atualiza totais, contadores e nível na primeira tentativa |

| `gerar\_dica\_ia` | Pede à IA uma dica sobre o erro; se falhar, usa a dica escrita |

| Páginas | Início, Exercícios e Progresso |



O arquivo `teste.py` testa a regra do nível sozinha, sem abrir o site:



```

py teste.py

```



\## Verificação



\- A regra do nível foi testada em 5 situações (`teste.py`).

\- O código de cada questão foi executado para conferir a resposta cadastrada.

\- O site foi testado do nível 1 ao 5 e de volta ao 1.

\- A dica da IA é conferida: se ela contiver a resposta certa, o site descarta e usa a dica escrita.



\## Uso de IA Generativa



\*\*No site:\*\* as dicas depois do erro são geradas pela API do Gemini (Google), sempre com o aviso "pode conter erros". A IA recebe apenas o código da questão, a resposta certa e a resposta do aluno; nenhum dado pessoal é enviado. A IA só é chamada quando o aluno erra.



\*\*No desenvolvimento:\*\* usei o Claude (Anthropic) como tutor, para explicar conceitos, dividir o projeto em partes e revisar o código. Todo o código foi revisado, testado e adaptado por mim, que assumo a responsabilidade pelo projeto.

