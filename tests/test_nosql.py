import json

from src.nosql import parse, print_catalog


def sample_catalog():
    return json.dumps([
        {
            "product_id": "101",
            "category": "Eletrônicos",
            "brand": "Marca Teste",
            "price": "149.90",
            "title": "Produto Teste"
        }
    ])


def test_round_trip():
    x = sample_catalog()

    assert parse(print_catalog(parse(x))) == parse(x)


def test_type_conversion():
    catalog = parse(sample_catalog())
    product = catalog[0]

    assert type(product["product_id"]) is int
    assert type(product["price"]) is float

    assert product["product_id"] == 101
    assert product["price"] == 149.90


def test_field_order():
    catalog = parse(sample_catalog())

    assert list(catalog[0].keys()) == [
        "product_id",
        "category",
        "brand",
        "price",
        "title"
    ]


def test_preserve_original_values():
    x = json.dumps([
        {
            "product_id": "102",
            "category": " Eletrônicos ",
            "brand": "Marca Original",
            "price": "99.90",
            "title": "Título Original"
        }
    ])

    product = parse(x)[0]

    assert product["category"] == " Eletrônicos "
    assert product["brand"] == "Marca Original"
    assert product["title"] == "Título Original"
