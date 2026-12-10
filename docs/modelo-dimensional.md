# Modelo Dimensional — MercadoFácil

## 1. Objetivo

Permitir análises de receita, comportamento dos usuários,
conversão e desempenho comercial por categoria de produto.

## 2. Granularidade

Cada registro da tabela fato representa um evento individual
realizado por um usuário sobre um produto.

Essa granularidade permite analisar visualizações,
adições ao carrinho e compras sem perder detalhes.

## 3. Esquema estrela

A tabela fato central está relacionada às dimensões
produto, usuário e tempo.

## 4. Tabelas

### fato_eventos

- event_id: chave primária.
- user_id: chave estrangeira.
- product_id: chave estrangeira.
- data_id: chave estrangeira.
- event_type: tipo de evento.
- price: valor associado ao evento.

### dim_produto

- product_id: chave primária.
- category: categoria.
- brand: marca.
- title: título.
- price: preço de catálogo.

### dim_usuario

- user_id: chave primária.

### dim_tempo

- data_id: chave primária.
- data: data do evento.
- ano: ano.
- mes: mês.
- dia: dia.

## 5. Medidas e indicadores

- Quantidade de eventos.
- Quantidade de compras.
- Receita total: soma dos preços dos eventos purchase.
- Taxa de conversão: compras divididas pelo total de eventos.
- Ticket médio: receita dividida pela quantidade de compras.

## 6. Justificativa

O esquema estrela simplifica consultas analíticas e
permite agregar os indicadores por categoria e período.

A granularidade por evento possibilita analisar diferentes
etapas do comportamento de compra.

## 7. Limitações

O dataset não possui informações demográficas dos usuários.

O preço de catálogo pode mudar ao longo do tempo.
Por isso, a receita deve utilizar o preço registrado
na tabela fato, e não o preço atual da dimensão produto.

O modelo dimensional é uma proposta lógica para consumo
analítico, não uma implantação de banco relacional.
