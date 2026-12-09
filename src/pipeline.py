import csv
import json
import sys
import subprocess
from pathlib import Path


def run(input_path, output_path):
    input_dir = Path(input_path).resolve()
    output_file = Path(output_path).resolve()
    output_dir = output_file.parent

    output_dir.mkdir(parents=True, exist_ok=True)

    main_file = Path(__file__).resolve().parent.parent / "main.py"

    def execute(stage, source, destination):
        print(f"Executando estágio: {stage}", flush=True)

        subprocess.run(
            [
                sys.executable,
                str(main_file),
                stage,
                "--input",
                str(source),
                "--output",
                str(destination)
            ],
            check=True
        )

    def read_csv(filename):
        with open(
            output_dir / filename,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:
            return list(csv.DictReader(file))

    def read_json(filename):
        with open(
            output_dir / filename,
            "r",
            encoding="utf-8"
        ) as file:
            return json.load(file)

    execute(
        "wordcount",
        input_dir / "titles.txt",
        output_dir / "wordcount.csv"
    )

    execute(
        "stream",
        input_dir / "events.jsonl",
        output_dir / "event_counts.csv"
    )

    execute(
        "nosql",
        input_dir / "products.json",
        output_dir / "catalog_query.json"
    )

    execute(
        "rdd",
        input_dir / "events.jsonl",
        output_dir / "revenue_by_user.csv"
    )

    execute(
        "sql",
        input_dir,
        output_dir / "revenue_by_category.csv"
    )

    execute(
        "ml",
        input_dir / "features.parquet",
        output_dir / "ml_metrics.json"
    )

    execute(
        "nlp",
        input_dir / "reviews.jsonl",
        output_dir / "sentiment.csv"
    )

    execute(
        "dw",
        output_dir / "revenue_by_category.csv",
        output_dir / "top_categories.csv"
    )

    execute(
        "viz",
        output_dir / "top_categories.csv",
        output_dir / "dashboard_dataset.csv"
    )

    event_counts = {
        row["event_type"]: int(row["count"])
        for row in read_csv("event_counts.csv")
    }

    products = read_json("catalog_query.json")

    users = len(read_csv("revenue_by_user.csv"))

    ranked = sorted(
        read_csv("top_categories.csv"),
        key=lambda row: int(row["rank"])
    )

    categories = [
        row["category"] for row in ranked
    ]

    ml_metrics = read_json("ml_metrics.json")

    sentiment_counts = {
        "neg": 0,
        "neu": 0,
        "pos": 0
    }

    for row in read_csv("sentiment.csv"):
        sentiment_counts[row["sentiment"]] += 1

    summary = {
        "event_counts": event_counts,
        "products_por_categoria": products,
        "usuarios_com_receita": users,
        "categorias_ranqueadas": categories,
        "top_category": categories[0] if categories else None,
        "ml_accuracy": float(ml_metrics["accuracy"]),
        "sentiment_counts": sentiment_counts
    }

    with open(
        output_file, "w", encoding="utf-8"
    ) as file:
        json.dump(
            summary,
            file,
            ensure_ascii=False,
            sort_keys=True,
            indent=2
        )
        file.write("\n")

    print(f"Pipeline concluído: {output_file}")
