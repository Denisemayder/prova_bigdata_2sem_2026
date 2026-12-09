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

    if args.estagio == "wordcount":
        from src.wordcount import run
        run(args.input, args.output)

    elif args.estagio == "stream":
        from src.stream import run
        run(args.input, args.output)

    elif args.estagio == "nosql":
        from src.nosql import run
        run(args.input, args.output)

    elif args.estagio == "rdd":
        from src.rdd import run
        run(args.input, args.output)

    elif args.estagio == "sql":
        from src.sql import run
        run(args.input, args.output)

    elif args.estagio == "ml":
        from src.ml import run
        run(args.input, args.output)

    elif args.estagio == "nlp":
        from src.nlp import run
        run(args.input, args.output)

    elif args.estagio == "dw":
        from src.dw import run
        run(args.input, args.output)

    elif args.estagio == "viz":
        from src.viz import run
        run(args.input, args.output)

    elif args.estagio == "pipeline":
        from src.pipeline import run
        run(args.input, args.output)

    elif args.estagio == "api":
        from src.api import run
        run(args.input, args.port)

    else:
        parser.error(f"Estágio ainda não implementado: {args.estagio}")


if __name__ == "__main__":
    main()
