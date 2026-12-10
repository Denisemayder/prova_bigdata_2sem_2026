# Regras de qualidade da camada Silver

## Camada Raw

Os arquivos originais são preservados sem alterações.

## Validação de eventos

| Regra | Tratamento |
|---|---|
| Campos obrigatórios nulos ou vazios | campo_obrigatorio_nulo |
| Identificadores numéricos ou timestamp incompatíveis | tipo_invalido |
| Evento diferente de view, add_to_cart ou purchase | event_type_invalido |
| Preço negativo, infinito, NaN ou incompatível | preco_invalido |
| Identificador de evento duplicado entre registros válidos | event_id_duplicado |

Todos os registros válidos com identificadores duplicados
são encaminhados para quarentena, evitando dupla contabilização.

## Validação de produtos

São verificados campos obrigatórios, categoria vazia,
preços inválidos e identificadores duplicados.

## Quarentena

Os registros rejeitados são armazenados em Parquet
com o motivo da rejeição.

## Camada Gold

- revenue_by_category: receita de compras por categoria,
  utilizando a mesma regra de negócio do estágio SQL.
- revenue_by_user: receita de compras por usuário.

## Teste local

Execução realizada em 09/12/2026.

- Eventos válidos: 60.
- Eventos rejeitados: 0.
- Produtos válidos: 10.
- Categorias: 3.
- Usuários com receita: 6.
- Receita total: R$ 1816,26.

## Limitações

A implementação atual valida eventos e produtos.
Reviews e features ainda não possuem tratamento Silver.
O teste com registros inválidos e a execução na AWS
ainda precisam ser realizados.
