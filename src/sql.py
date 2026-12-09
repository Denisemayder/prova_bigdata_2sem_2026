import csv
import os
from pyspark.sql import SparkSession


def run(input_path, output_path):
    spark = (
        SparkSession.builder
        .appName("RevenueByCategory")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        # Caminhos dos arquivos Parquet
        events_path = os.path.join(input_path, "events.parquet")
        products_path = os.path.join(input_path, "products.parquet")

        # Leitura dos arquivos Parquet
        events = spark.read.parquet(events_path)
        products = spark.read.parquet(products_path)

        # Registro das tabelas temporárias
        events.createOrReplaceTempView("events")
        products.createOrReplaceTempView("products")

        # Consulta SQL para calcular a receita por categoria
        revenue = spark.sql("""
            SELECT
                p.category AS category,
                SUM(e.price) AS revenue
            FROM events e
            INNER JOIN products p
                ON e.product_id = p.product_id
            WHERE e.event_type = 'purchase'
            GROUP BY p.category
            ORDER BY p.category ASC
        """)

        # Recuperação dos resultados
        results = revenue.collect()

        # Criação do diretório de saída
        os.makedirs(
            os.path.dirname(output_path) or ".",
            exist_ok=True
        )

        # Gravação do CSV em UTF-8
        with open(
            output_path, "w", encoding="utf-8", newline=""
        ) as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["category", "revenue"])

            for row in results:
                writer.writerow([
                    row["category"],
                    f'{row["revenue"]:.2f}'
                ])

        print(f"SQL concluído: {output_path}")
        print(f"Total de categorias: {len(results)}")

    finally:
        spark.stop()
