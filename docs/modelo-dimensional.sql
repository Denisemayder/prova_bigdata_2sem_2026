CREATE TABLE dim_produto (
    product_id VARCHAR(100) PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    brand VARCHAR(100),
    title VARCHAR(255),
    price DECIMAL(12,2)
);

CREATE TABLE dim_usuario (
    user_id VARCHAR(100) PRIMARY KEY
);

CREATE TABLE dim_tempo (
    data_id INTEGER PRIMARY KEY,
    data DATE NOT NULL,
    ano INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    dia INTEGER NOT NULL
);

CREATE TABLE fato_eventos (
    event_id VARCHAR(100) PRIMARY KEY,
    user_id VARCHAR(100) NOT NULL,
    product_id VARCHAR(100) NOT NULL,
    data_id INTEGER NOT NULL,
    event_type VARCHAR(20) NOT NULL,
    price DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (user_id)
        REFERENCES dim_usuario(user_id),

    FOREIGN KEY (product_id)
        REFERENCES dim_produto(product_id),

    FOREIGN KEY (data_id)
        REFERENCES dim_tempo(data_id),

    CHECK (event_type IN ('view', 'add_to_cart', 'purchase')),
    CHECK (price >= 0)
);

-- Pergunta: qual categoria apresenta maior receita?

SELECT
    p.category,
    SUM(f.price) AS revenue
FROM fato_eventos f
JOIN dim_produto p
    ON f.product_id = p.product_id
WHERE f.event_type = 'purchase'
GROUP BY p.category
ORDER BY revenue DESC, p.category ASC;
