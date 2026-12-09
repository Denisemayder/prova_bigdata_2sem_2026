import json
import csv
import os


POSITIVE_WORDS = set(
    "excelente adorei recomendo otima rapida satisfeito "
    "perfeito funcionou bem gostei muito bastante super qualidade".split()
)

NEGATIVE_WORDS = set(
    "pessimo quebrou nao ruim defeito horrivel "
    "decepcionado fraco perda".split()
)


def run(input_path, output_path):
    results = []

    with open(input_path, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            review = json.loads(line)
            review_id = review["review_id"]
            tokens = review["text"].split()

            positive_count = sum(
                1 for token in tokens if token in POSITIVE_WORDS
            )

            negative_count = sum(
                1 for token in tokens if token in NEGATIVE_WORDS
            )

            if positive_count > negative_count:
                sentiment = "pos"
            elif negative_count > positive_count:
                sentiment = "neg"
            else:
                sentiment = "neu"

            results.append(
                (review_id, len(tokens), sentiment)
            )

    results.sort(key=lambda row: row[0])

    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    with open(
        output_path, "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["review_id", "tokens", "sentiment"])
        writer.writerows(results)

    print(f"NLP concluído: {output_path}")
    print(f"Total de avaliações: {len(results)}")
