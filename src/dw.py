import csv
import os
from decimal import Decimal


def run(input_path, output_path):
    categories = []

    with open(input_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            categories.append(
                (row["category"], Decimal(row["revenue"]))
            )

    categories.sort(key=lambda row: (-row[1], row[0]))

    top_categories = categories[:5]

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    with open(
        output_path, "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["category", "revenue", "rank"])

        for rank, (category, revenue) in enumerate(
            top_categories, start=1
        ):
            writer.writerow(
                [category, f"{revenue:.2f}", rank]
            )

    print(f"Data Warehouse concluído: {output_path}")
    print(f"Total de categorias: {len(top_categories)}")
