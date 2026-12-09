import csv
import os
from decimal import Decimal


def run(input_path, output_path):
    categories = []

    with open(input_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            categories.append(
                (
                    row["category"],
                    Decimal(row["revenue"]),
                    int(row["rank"])
                )
            )

    categories.sort(key=lambda row: row[2])

    total_revenue = sum(
        (row[1] for row in categories),
        Decimal("0")
    )

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    with open(
        output_path, "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.writer(file, lineterminator="\n")

        writer.writerow(
            ["category", "revenue", "rank", "pct_share"]
        )

        for category, revenue, rank in categories:
            if total_revenue != 0:
                pct_share = revenue / total_revenue * 100
            else:
                pct_share = Decimal("0")

            writer.writerow(
                [
                    category,
                    f"{revenue:.2f}",
                    rank,
                    f"{pct_share:.2f}"
                ]
            )

    print(f"Visualização concluída: {output_path}")
    print(f"Total de categorias: {len(categories)}")
    print(f"Receita total: {total_revenue:.2f}")
