import json
import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


def run(input_path, output_path):
    # Carregamento dos dados
    df = pd.read_parquet(input_path)

    # Seleção das features e do rótulo
    X = df[["price", "price_ratio", "user_bucket"]]
    y = df["converteu"]

    # Separação dos dados: 70% treino e 30% teste
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.3,
        random_state=42,
        shuffle=True
    )

    # Criação do modelo de classificação
    model = DecisionTreeClassifier(random_state=42)

    # Treinamento do modelo
    model.fit(X_train, y_train)

    # Realização das previsões
    predictions = model.predict(X_test)

    # Cálculo da acurácia
    accuracy = round(float(accuracy_score(y_test, predictions)), 4)

    # Organização das métricas
    metrics = {
        "accuracy": accuracy
    }

    # Criação do diretório de saída
    os.makedirs(
        os.path.dirname(output_path) or ".",
        exist_ok=True
    )

    # Gravação do resultado em JSON
    with open(
        output_path, "w", encoding="utf-8", newline="\n"
    ) as file:
        json.dump(metrics, file, ensure_ascii=False, indent=2)
        file.write("\n")

    print(f"ML concluído: {output_path}")
    print(f"Total de registros: {len(df)}")
    print(f"Registros de treinamento: {len(X_train)}")
    print(f"Registros de teste: {len(X_test)}")
    print(f"Acurácia: {accuracy:.4f}")
