import argparse
import os


def main():
    parser = argparse.ArgumentParser(
        description="Execução dos estágios de Big Data"
    )

    parser.add_argument("estagio", type=str, choices=[
        "wordcount", "stream", "nosql", "rdd", "sql",
        "ml", "nlp", "dw", "viz", "pipeline", "api"
    ])
    parser.add_argument("--input", type=str, required=True)
    parser.add_argument("--output", type=str)
    parser.add_argument("--port", type=int, default=8000)

    args = parser.parse_args()

    if not os.path.exists(args.input):
        parser.error(f"Caminho de entrada não existe: {args.input}")

    if args.estagio != "api" and not args.output:
        parser.error("--output é obrigatório, exceto para o estágio api")

    print(f"Estágio: {args.estagio}")
    print(f"Entrada: {args.input}")
    print(f"Saída: {args.output}")
    print(f"Porta: {args.port}")


if __name__ == "__main__":
    main()
