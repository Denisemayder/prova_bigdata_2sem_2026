import json
import os
import unittest
import urllib.request
import urllib.error

from concurrent.futures import ThreadPoolExecutor


BASE = os.environ.get(
    "API_URL",
    "http://127.0.0.1:8000"
)


def request(path, method="GET"):
    req = urllib.request.Request(
        BASE + path,
        method=method
    )

    try:
        response = urllib.request.urlopen(
            req,
            timeout=10
        )
    except urllib.error.HTTPError as error:
        response = error

    with response:
        return (
            response.code,
            json.loads(response.read().decode("utf-8"))
        )


class TestAPI(unittest.TestCase):

    def test_health(self):
        status, data = request("/health")
        self.assertEqual(status, 200)
        self.assertEqual(data, {"status": "ok"})

    def test_receitas(self):
        status, data = request("/receita-por-categoria")
        self.assertEqual(status, 200)

        categories = [row["category"] for row in data]

        self.assertEqual(categories, sorted(categories))

        for row in data:
            self.assertRegex(
                row["revenue"],
                r"^-?\d+\.\d{2}$"
            )

    def test_categoria(self):
        status, data = request("/receita-por-categoria")
        self.assertEqual(status, 200)

        for row in data:
            status, result = request(
                "/receita-por-categoria/" + row["category"]
            )
            self.assertEqual(status, 200)
            self.assertEqual(result, row)

    def test_categoria_inexistente(self):
        status, data = request(
            "/receita-por-categoria/inexistente"
        )
        self.assertEqual(status, 404)
        self.assertIn("erro", data)

    def test_top_categorias(self):
        status, data = request("/top-categorias")
        self.assertEqual(status, 200)

        ranks = [row["rank"] for row in data]

        self.assertEqual(ranks, sorted(ranks))

        for row in data:
            self.assertIsInstance(row["rank"], int)
            self.assertRegex(row["revenue"], r"^-?\d+\.\d{2}$")
            self.assertRegex(row["pct_share"], r"^-?\d+\.\d{2}$")

    def test_resumo(self):
        status, data = request("/resumo")
        self.assertEqual(status, 200)

        self.assertEqual(set(data), {
            "event_counts",
            "products_por_categoria",
            "usuarios_com_receita",
            "categorias_ranqueadas",
            "top_category",
            "ml_accuracy",
            "sentiment_counts"
        })

    def test_endpoint_inexistente(self):
        status, data = request("/inexistente")
        self.assertEqual(status, 404)
        self.assertIn("erro", data)

    def test_metodo_nao_permitido(self):
        status, data = request("/health", "POST")
        self.assertEqual(status, 405)
        self.assertIn("erro", data)

    def test_concorrencia(self):
        with ThreadPoolExecutor(max_workers=10) as executor:
            results = list(
                executor.map(
                    lambda _: request("/health"),
                    range(30)
                )
            )

        for status, data in results:
            self.assertEqual(status, 200)
            self.assertEqual(data, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
