import json
import os
from collections import Counter


def parse(text):
    catalog = json.loads(text)

    if not isinstance(catalog, list):
        raise ValueError("O catálogo deve ser uma lista de produtos")

    documents = []

    for product in catalog:
        document = {
            "product_id": int(product["product_id"]),
            "category": product["category"],
            "brand": product["brand"],
            "price": float(product["price"]),
            "title": product["title"]
        }

        documents.append(document)

    return documents


def print_catalog(catalog):
    return json.dumps(
        catalog,
        ensure_ascii=False,
        indent=2
    )


def run(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as file:
        catalog = parse(file.read())

    counts = Counter(
        product["category"] for product in catalog
    )

    results = dict(sorted(counts.items()))

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8", newline="\n") as file:
        file.write(print_catalog(results))
        file.write("\n")

    print(f"NoSQL concluído: {output_path}")
    print(f"Total de produtos: {len(catalog)}")
    print(f"Total de categorias: {len(counts)}")
