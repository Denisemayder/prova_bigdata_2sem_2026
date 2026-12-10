# Fundamentos de Big Data — MercadoFácil

## 1. Características de Big Data

### Volume
O dataset em escala utilizado no teste contém 100.000 eventos,
5.000 produtos e 25.000 avaliações, ocupando aproximadamente 20 MB.

O arquivo events.jsonl possui 12.919.815 bytes.

### Velocidade
O pipeline processou o dataset em 46,493 segundos.
O estágio de streaming utiliza Spark Structured Streaming
para processar os eventos.

O teste foi realizado com dados previamente gerados,
não representando uma ingestão contínua em produção.

### Variedade
O projeto utiliza diferentes formatos de dados:

- TXT: títulos dos produtos.
- JSON: catálogo de produtos.
- JSONL: eventos e avaliações.
- Parquet: dados estruturados e features.
- CSV: resultados analíticos.

### Veracidade
A qualidade dos dados depende da validação dos tipos,
tratamento de valores nulos, duplicatas e registros inválidos.

### Valor
Os dados permitem identificar categorias com maior receita,
analisar conversões e compreender avaliações dos clientes.

A receita total no teste em escala foi de R$ 2.486.583,81.

## 2. Estratégia de escalabilidade

O Apache Spark permite distribuir o processamento entre
múltiplos executores.

O formato Parquet reduz o volume de leitura por meio de
compressão e armazenamento colunar.

O particionamento pode melhorar consultas seletivas,
mas partições excessivamente pequenas aumentam a quantidade
de arquivos e o custo operacional.

A arquitetura raw, silver e gold separa ingestão,
validação e consumo analítico.

O teste local utilizou 100.000 eventos devido aos recursos
disponíveis no notebook, que possui aproximadamente 6,9 GiB
de memória RAM.

## 3. Ética, segurança e privacidade

O tratamento de dados pessoais deve observar os princípios
da Lei Geral de Proteção de Dados (LGPD).

Em um ambiente de produção, recomenda-se:

- Minimização dos dados pessoais coletados.
- Pseudonimização dos identificadores de usuários.
- Controle de acesso por menor privilégio.
- Criptografia em trânsito e em repouso.
- Definição de políticas de retenção e exclusão.
- Monitoramento de acessos.
- Avaliação de possíveis vieses dos modelos.

Os dados utilizados neste projeto são sintéticos.

## 4. HDFS

Considerando o arquivo events.jsonl gerado no teste em escala:

- Tamanho: 12.919.815 bytes.
- Tamanho do bloco: 128 MiB (134.217.728 bytes).
- Fator de replicação: 3.

Quantidade de blocos:

ceil(12.919.815 / 134.217.728) = 1 bloco.

Quantidade de réplicas: 1 x 3 = 3.

Espaço ocupado pelos dados replicados:

12.919.815 x 3 = 38.759.445 bytes.

Isso corresponde a aproximadamente 36,96 MiB,
desconsiderando metadados e outras estruturas do HDFS.

O último bloco não precisa ocupar integralmente 128 MiB.

O HDFS é apresentado como exercício conceitual.
A arquitetura de nuvem proposta utiliza Amazon S3.
