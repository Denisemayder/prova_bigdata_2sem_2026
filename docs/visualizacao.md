# Visualização de Dados — MercadoFácil

## 1. Receita por categoria

**Pergunta de negócio:** Qual categoria apresenta o maior faturamento?

![Receita por categoria](img/receita_por_categoria.png)

### Interpretação

A categoria moda apresentou a maior receita, com R$ 506.196,68,
seguida por livros, com R$ 505.928,14.

### Justificativa

O gráfico de barras permite comparar diretamente os valores
de receita entre as categorias e identificar diferenças
de desempenho comercial.

## 2. Participação na receita total

**Pergunta de negócio:** Como a receita total está distribuída
entre as categorias?

![Participação na receita](img/participacao_receita.png)

### Interpretação

A categoria moda representa 20,36% da receita total,
enquanto casa representa 19,15%.

A distribuição é relativamente equilibrada entre as cinco
categorias.

### Justificativa

O gráfico de setores permite visualizar a participação
proporcional de cada categoria na receita total.

## Fonte dos dados

Os gráficos foram produzidos a partir do arquivo
outputs/escala/dashboard_dataset.csv, gerado pelo pipeline
executado sobre 100.000 eventos, utilizando seed 42.

A receita total identificada foi de R$ 2.486.583,81.

A geração das imagens foi realizada com Python e Matplotlib,
em ambiente virtual separado das dependências principais.
