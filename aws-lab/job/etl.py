import argparse

from pyspark.sql import SparkSession, Window
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType, StructField, StringType
)


def run(input_path, output_path):
    spark = (
        SparkSession.builder
        .appName("MercadoFacilETL")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    spark.conf.set("spark.sql.shuffle.partitions", "8")

    raw = input_path.rstrip("/")
    out = output_path.rstrip("/")

    try:
        fields = [
            "event_id", "user_id", "product_id",
            "event_type", "price", "ts"
        ]

        schema = StructType([
            StructField(name, StringType(), True)
            for name in fields
        ])

        events = (
            spark.read.text(f"{raw}/events.jsonl")
            .withColumn("registro_original", F.col("value"))
            .withColumn("parsed", F.from_json("value", schema))
            .select("registro_original", "parsed.*")
        )

        missing = F.lit(False)

        for name in fields:
            missing = missing | F.col(name).isNull() | (
                F.trim(F.col(name)) == ""
            )

        events = (
            events
            .withColumn("user_typed", F.col("user_id").cast("long"))
            .withColumn("product_typed", F.col("product_id").cast("long"))
            .withColumn("price_typed", F.col("price").cast("double"))
            .withColumn("ts_typed", F.col("ts").cast("long"))
        )

        events = events.withColumn(
            "motivo",
            F.when(missing, "campo_obrigatorio_nulo")
            .when(
                F.col("user_typed").isNull()
                | F.col("product_typed").isNull()
                | F.col("ts_typed").isNull(),
                "tipo_invalido"
            )
            .when(
                ~F.col("event_type").isin(
                    "view", "add_to_cart", "purchase"
                ),
                "event_type_invalido"
            )
            .when(
                F.col("price_typed").isNull()
                | F.isnan("price_typed")
                | (F.abs(F.col("price_typed")) == float("inf"))
                | (F.col("price_typed") < 0),
                "preco_invalido"
            )
        )

        invalid = events.filter(F.col("motivo").isNotNull())

        valid = events.filter(F.col("motivo").isNull())

        window = Window.partitionBy("event_id")

        valid = valid.withColumn(
            "duplicados", F.count("*").over(window)
        )

        duplicates = (
            valid.filter(F.col("duplicados") > 1)
            .withColumn("motivo", F.lit("event_id_duplicado"))
            .drop("duplicados")
        )

        quarantine = invalid.unionByName(duplicates)

        silver = (
            valid.filter(F.col("duplicados") == 1)
            .select(
                "event_id",
                F.col("user_typed").alias("user_id"),
                F.col("product_typed").alias("product_id"),
                "event_type",
                F.col("price_typed").alias("price"),
                F.col("ts_typed").alias("ts")
            )
        )

        silver.write.mode("overwrite").parquet(
            f"{out}/silver/events"
        )

        quarantine.select(
            "registro_original", "event_id", "motivo"
        ).write.mode("overwrite").parquet(
            f"{out}/quarentena/events"
        )

        products = spark.read.parquet(
            f"{raw}/products.parquet"
        )

        product_valid = (
            F.col("product_id").isNotNull()
            & F.col("category").isNotNull()
            & (F.trim(F.col("category")) != "")
            & F.col("brand").isNotNull()
            & F.col("title").isNotNull()
            & F.col("price").isNotNull()
            & ~F.isnan("price")
            & (F.abs(F.col("price")) != float("inf"))
            & (F.col("price") >= 0)
        )

        products = products.withColumn(
            "motivo",
            F.when(
                ~product_valid,
                F.lit("produto_invalido")
            )
        )

        products = products.withColumn(
            "duplicados",
            F.count("*").over(Window.partitionBy("product_id"))
        )

        products = products.withColumn(
            "motivo",
            F.when(
                F.col("motivo").isNotNull(), F.col("motivo")
            ).when(
                F.col("duplicados") > 1,
                F.lit("product_id_duplicado")
            )
        )

        products.filter(
            F.col("motivo").isNotNull()
        ).drop("duplicados").write.mode("overwrite").parquet(
            f"{out}/quarentena/products"
        )

        products = products.filter(
            F.col("motivo").isNull()
        ).drop("motivo", "duplicados")

        products.write.mode("overwrite").parquet(
            f"{out}/silver/products"
        )

        purchases = silver.filter(
            F.col("event_type") == "purchase"
        )

        revenue_category = (
            purchases.alias("e")
            .join(
                products.alias("p"),
                F.col("e.product_id") == F.col("p.product_id"),
                "inner"
            )
            .groupBy(F.col("p.category").alias("category"))
            .agg(
                F.round(F.sum("e.price"), 2).alias("revenue")
            )
        )

        revenue_user = (
            purchases.groupBy("user_id")
            .agg(
                F.round(F.sum("price"), 2).alias("revenue")
            )
        )

        revenue_category.write.mode("overwrite").parquet(
            f"{out}/gold/revenue_by_category"
        )

        revenue_user.write.mode("overwrite").parquet(
            f"{out}/gold/revenue_by_user"
        )

        print("===== RESULTADOS ETL =====")
        print("Eventos validos:", silver.count())
        print("Eventos rejeitados:", quarantine.count())
        print("Produtos validos:", products.count())

        print("===== RECEITA POR CATEGORIA =====")
        revenue_category.orderBy("category").show()

        print("===== RECEITA POR USUARIO =====")
        revenue_user.orderBy("user_id").show()

        print("ETL CONCLUIDO COM SUCESSO")

    finally:
        spark.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input_path", required=True)
    parser.add_argument("--output_path", required=True)

    args, _ = parser.parse_known_args()

    run(args.input_path, args.output_path)
