# API REST — MercadoFácil

## 1. Objetivo

Disponibilizar os resultados analíticos do pipeline
por meio de endpoints HTTP.

A implementação utiliza a biblioteca padrão do Python,
com ThreadingHTTPServer para atender requisições concorrentes.

## 2. Arquivos de entrada

A API utiliza os seguintes arquivos:

- revenue_by_category.csv
- top_categories.csv
- dashboard_dataset.csv
- pipeline_summary.json

Os arquivos são carregados durante a inicialização.

A API não altera os dados de entrada e não depende
de serviços externos ou credenciais AWS.

## 3. Inicialização

Executar previamente o pipeline:

    ./run.sh pipeline --input data/amostra --output outputs/pipeline_summary.json

Inicializar a API:

    ./run.sh api --input outputs --port 8000

A aplicação utiliza o endereço 0.0.0.0 e a porta
8000 por padrão.

## 4. Execução com Docker

    docker run --rm -p 8000:8000 \
      -v "$PWD:/app:ro" \
      -w /app \
      prova-bigdata:local \
      ./run.sh api --input outputs --port 8000

## 5. Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | /health | Verifica disponibilidade |
| GET | /receita-por-categoria | Lista receitas por categoria |
| GET | /receita-por-categoria/{categoria} | Consulta categoria específica |
| GET | /top-categorias | Retorna ranking e participação |
| GET | /resumo | Retorna resumo do pipeline |

## 6. Exemplos de utilização

Verificação de disponibilidade:

    curl http://localhost:8000/health

Resposta:

    {"status":"ok"}

Consulta das categorias:

    curl http://localhost:8000/receita-por-categoria

Consulta específica:

    curl http://localhost:8000/receita-por-categoria/livros

Exemplo de resposta na amostra:

    {"category":"livros","revenue":"885.52"}

Ranking:

    curl http://localhost:8000/top-categorias

Resumo:

    curl http://localhost:8000/resumo

## 7. Contrato de dados

As respostas utilizam JSON com codificação UTF-8.

As receitas e participações são representadas como
strings com duas casas decimais.

O campo rank é representado como inteiro.

A listagem de receitas é ordenada por categoria.
O ranking é ordenado pelo campo rank.

## 8. Tratamento de erros

| Código HTTP | Significado |
|---|---|
| 200 | Requisição realizada com sucesso |
| 404 | Categoria ou endpoint inexistente |
| 405 | Método HTTP não permitido |

As respostas de erro utilizam um objeto JSON
contendo o campo erro.

Exemplos de teste:

    curl -i http://localhost:8000/inexistente

    curl -i -X POST http://localhost:8000/health

## 9. Validação

Foram verificadas oito requisições HTTP, incluindo
consultas válidas, categoria inexistente, rota inexistente
e método POST não permitido.

## 10. Limitações

A API disponibiliza resultados previamente processados.

Não possui autenticação, atualização automática dos dados
ou mecanismos avançados de segurança.

Em produção, seria necessário acrescentar autenticação,
HTTPS, monitoramento e controle de requisições.
