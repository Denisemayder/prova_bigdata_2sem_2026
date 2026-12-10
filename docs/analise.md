# Análise dos Resultados — MercadoFácil

## 1. Comparação dos datasets

| Indicador | Amostra | Escala |
|---|---:|---:|
| Eventos | 60 | 100000 |
| Produtos | 10 | 5000 |
| Avaliações | 15 | 25000 |
| Visualizações | 40 | 60236 |
| Adições ao carrinho | 14 | 29935 |
| Compras | 6 | 9829 |
| Usuários com receita | 6 | 50 |
| Receita total (R$) | 1816,26 | 2486583,81 |
| Categoria líder | Livros | Moda |
| Acurácia | 94,44% | 81,03% |

O pipeline em escala foi executado em 46,493 segundos,
com código de saída zero.

A proporção de eventos de compra foi de 10% na amostra
e 9,829% na escala.

## 2. Análise comercial

Na amostra, livros apresentou a maior receita.

Na escala, moda apresentou receita de R$ 506.196,68,
seguida por livros, com R$ 505.928,14.

A distribuição da receita entre as cinco categorias
foi relativamente equilibrada.

## 3. Machine Learning

Foi utilizada uma árvore de decisão com divisão de
70% para treinamento e 30% para teste, utilizando seed 42.

As variáveis utilizadas foram price, price_ratio
e user_bucket.

### Comparação com baseline

A baseline foi construída com DummyClassifier,
utilizando a estratégia most_frequent.

Essa estratégia foi escolhida porque permite verificar
se o modelo supera uma previsão simples baseada na
classe majoritária.

| Dataset | Modelo | Baseline |
|---|---:|---:|
| Amostra | 94,44% | 88,89% |
| Escala | 81,03% | 89,90% |

Na amostra, o modelo superou a baseline.

Na escala, o modelo apresentou desempenho inferior,
demonstrando que a acurácia isolada não é suficiente
para avaliar sua qualidade.

O dataset em escala possui 90171 registros sem conversão
e 9829 registros com conversão.

Esse desbalanceamento favorece previsões da classe
majoritária.

### Vazamento de dados

A variável event_type_idx não foi utilizada porque
representa o tipo de evento, incluindo purchase.

Como a variável alvo converteu é derivada desse evento,
sua utilização revelaria diretamente a resposta ao modelo,
provocando vazamento de dados.

### Melhorias propostas

- Avaliar precisão, recall, F1-score e matriz de confusão.
- Utilizar validação cruzada estratificada.
- Avaliar pesos para classes desbalanceadas.
- Comparar diferentes algoritmos.
- Controlar a profundidade da árvore.
- Investigar novas features disponíveis antes da conversão.

## 4. Processamento de Linguagem Natural

| Sentimento | Amostra | Escala |
|---|---:|---:|
| Negativo | 10 | 8353 |
| Neutro | 3 | 8311 |
| Positivo | 2 | 8336 |

### Relação entre sentimento e avaliação

| Sentimento | Rating médio amostra | Rating médio escala |
|---|---:|---:|
| Negativo | 1,50 | 1,51 |
| Neutro | 3,00 | 3,00 |
| Positivo | 4,00 | 4,50 |

Os resultados demonstraram associação entre o sentimento
classificado e a nota atribuída ao produto.

Na escala, avaliações com notas 1 e 2 foram classificadas
como negativas, nota 3 como neutra e notas 4 e 5 como positivas.

Entretanto, os dados são sintéticos e essa correspondência
não garante o mesmo desempenho em avaliações reais.

O método baseado em léxico possui limitações relacionadas
a ironia, contexto, ambiguidades e negação.

## 5. Limitações gerais

- Utilização de dados sintéticos.
- Execução local com recursos computacionais limitados.
- Volume inferior aos cinco milhões de eventos padrão.
- Desbalanceamento das classes de conversão.
- Ausência de validação com dados reais de produção.
- Teste de streaming sobre arquivos previamente gerados.

## 6. Conclusão

O pipeline integrou processamento de dados, consultas
analíticas, Machine Learning, NLP e visualização.

Os resultados demonstram a viabilidade técnica da solução
no ambiente local, mas também indicam oportunidades de
melhoria na qualidade preditiva e na escalabilidade.

O modelo de conversão ainda não demonstrou desempenho
suficiente para utilização em produção.
