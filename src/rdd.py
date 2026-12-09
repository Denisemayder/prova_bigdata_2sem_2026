import csv
import json
import os
from pyspark import SparkConf, SparkContext


def run(input_path, output_path):
    conf = (
        SparkConf()
        .setAppName("RevenueByUser")
        .setMaster("local[*]")
    )

    sc = SparkContext(conf=conf)
    sc.setLogLevel("WARN")

    try:
        # Leitura dos eventos
        lines = sc.textFile(input_path)

        # Conversão das linhas JSON em dicionários
        events = lines.map(json.loads)

        # Seleção dos eventos de compra
        purchases = events.filter(
            lambda event: event["event_type"] == "purchase"
        )

        # Criação dos pares de usuário e preço
        pairs = purchases.map(
            lambda event: (
                int(event["user_id"]),
                float(event["price"])
            )
        )

        # Soma da receita por usuário
        revenue = pairs.reduceByKey(
            lambda a, b: a + b
        )

        # Ordenação numérica pelo identificador do usuário
        sorted_revenue = revenue.sortByKey()

        # Recuperação dos resultados
        results = sorted_revenue.collect()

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
            writer.writerow(["user_id", "revenue"])

            for user_id, total in results:
                writer.writerow([
                    user_id,
                    f"{total:.2f}"
                ])

        print(f"RDD concluído: {output_path}")
        print(f"Total de usuários: {len(results)}")

    finally:
        sc.stop()
