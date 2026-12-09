import csv
import json

from decimal import Decimal
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote


def run(input_path, port=8000):
    directory = Path(input_path)

    def read_csv(filename):
        with open(
            directory / filename,
            "r",
            encoding="utf-8",
            newline=""
        ) as file:
            return list(csv.DictReader(file))

    revenues = [
        {
            "category": row["category"],
            "revenue": f'{Decimal(row["revenue"]):.2f}'
        }
        for row in read_csv("revenue_by_category.csv")
    ]

    revenues.sort(key=lambda row: row["category"])

    revenue_index = {
        row["category"]: row
        for row in revenues
    }

    read_csv("top_categories.csv")

    dashboard = [
        {
            "category": row["category"],
            "revenue": f'{Decimal(row["revenue"]):.2f}',
            "rank": int(row["rank"]),
            "pct_share": f'{Decimal(row["pct_share"]):.2f}'
        }
        for row in read_csv("dashboard_dataset.csv")
    ]

    dashboard.sort(key=lambda row: row["rank"])

    with open(
        directory / "pipeline_summary.json",
        "r",
        encoding="utf-8"
    ) as file:
        summary = json.load(file)

    class Handler(BaseHTTPRequestHandler):

        def respond(self, status, data):
            body = json.dumps(
                data,
                ensure_ascii=False,
                sort_keys=True
            ).encode("utf-8")

            self.send_response(status)
            self.send_header(
                "Content-Type",
                "application/json; charset=utf-8"
            )
            self.send_header(
                "Content-Length",
                str(len(body))
            )

            if status == 405:
                self.send_header("Allow", "GET")

            self.end_headers()

            if self.command != "HEAD":
                self.wfile.write(body)

        def do_GET(self):
            path = unquote(urlsplit(self.path).path)

            if path == "/health":
                self.respond(200, {"status": "ok"})

            elif path == "/receita-por-categoria":
                self.respond(200, revenues)

            elif path.startswith("/receita-por-categoria/"):
                category = path[len("/receita-por-categoria/"):]

                if category in revenue_index:
                    self.respond(
                        200,
                        revenue_index[category]
                    )
                else:
                    self.respond(
                        404,
                        {"erro": "Categoria não encontrada"}
                    )

            elif path == "/top-categorias":
                self.respond(200, dashboard)

            elif path == "/resumo":
                self.respond(200, summary)

            else:
                self.respond(
                    404,
                    {"erro": "Endpoint não encontrado"}
                )

        def method_not_allowed(self):
            self.respond(
                405,
                {"erro": "Método não permitido"}
            )

        do_POST = method_not_allowed
        do_PUT = method_not_allowed
        do_PATCH = method_not_allowed
        do_DELETE = method_not_allowed
        do_OPTIONS = method_not_allowed
        do_HEAD = method_not_allowed
        do_TRACE = method_not_allowed
        do_CONNECT = method_not_allowed

    server = ThreadingHTTPServer(
        ("0.0.0.0", port),
        Handler
    )

    print(
        f"API disponível na porta {port}",
        flush=True
    )

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
