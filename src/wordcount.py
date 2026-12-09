import csv
import os
from pyspark import SparkConf, SparkContext


def run(input_path, output_path):
    conf = SparkConf().setAppName("WordCount").setMaster("local[*]")
    sc = SparkContext(conf=conf)

    try:
        # Leitura do arquivo de entrada
        lines = sc.textFile(input_path)

        # Separação das linhas em palavras
        words = lines.flatMap(lambda line: line.split())

        # Map: associa cada palavra ao valor 1
        pairs = words.map(lambda word: (word, 1))

        # Shuffle e Reduce: soma as ocorrências
        counts = pairs.reduceByKey(lambda a, b: a + b)

        # Ordenação por quantidade decrescente e palavra crescente
        sorted_counts = counts.sortBy(
            lambda item: (-item[1], item[0])
        )

        # Recuperação dos resultados
        results = sorted_counts.collect()

        # Criação do diretório de saída, se necessário
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        # Gravação de um único arquivo CSV em UTF-8
        with open(output_path, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(["word", "count"])
            writer.writerows(results)

        print(f"WordCount concluído: {output_path}")

    finally:
        # Encerramento do contexto Spark
        sc.stop()
