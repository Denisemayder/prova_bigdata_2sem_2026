import csv
import os
import shutil
import tempfile

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType


def run(input_path, output_path):
    spark = (
        SparkSession.builder
        .appName("EventStreaming")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            # Diretório exclusivo para o arquivo de entrada
            stream_dir = os.path.join(temp_dir, "input")
            checkpoint_dir = os.path.join(temp_dir, "checkpoint")

            os.makedirs(stream_dir, exist_ok=True)

            shutil.copy2(input_path, stream_dir)

            # Definição explícita do schema
            schema = StructType([
                StructField("event_type", StringType(), True)
            ])

            # Leitura dos eventos como fluxo
            events = (
                spark.readStream
                .schema(schema)
                .json(stream_dir)
            )

            # Agrupamento e contagem dos eventos
            counts = events.groupBy("event_type").count()

            # Processamento dos eventos disponíveis
            query = (
                counts.writeStream
                .format("memory")
                .queryName("event_counts")
                .outputMode("complete")
                .option("checkpointLocation", checkpoint_dir)
                .trigger(availableNow=True)
                .start()
            )

            # Aguardar a conclusão do processamento
            query.awaitTermination()

            # Recuperação dos resultados ordenados
            results = (
                spark.table("event_counts")
                .orderBy("event_type")
                .collect()
            )

            # Criação do diretório de saída
            os.makedirs(
                os.path.dirname(output_path) or ".",
                exist_ok=True
            )

            # Gravação de um único CSV em UTF-8
            with open(
                output_path, "w", encoding="utf-8", newline=""
            ) as file:
                writer = csv.writer(file, lineterminator="\n")
                writer.writerow(["event_type", "count"])

                for row in results:
                    writer.writerow([
                        row["event_type"],
                        row["count"]
                    ])

            total = sum(row["count"] for row in results)

            print(f"Stream concluído: {output_path}")
            print(f"Total de eventos processados: {total}")

    finally:
        spark.stop()
