import os

import pandas as pd
import matplotlib.pyplot as plt

RESULTS_FILE = "results/results.csv"

CHARTS_FOLDER = "results/charts"

os.makedirs(CHARTS_FOLDER, exist_ok=True)

# lê CSV
df = pd.read_csv(RESULTS_FILE)

# pega apenas médias
df_average = df[
    df["execution"] == "AVERAGE"
].copy()

# converte colunas
df_average["time"] = (
    df_average["time"]
    .astype(float)
)

df_average["workers"] = (
    df_average["workers"]
    .astype(int)
)

df_average["pokemons"] = (
    df_average["pokemons"]
    .astype(int)
)

# gráfico por quantidade
pokemon_amounts = (
    df_average["pokemons"]
    .unique()
)

for amount in pokemon_amounts:

    filtered = df_average[
        df_average["pokemons"] == amount
    ]

    plt.figure(figsize=(10, 6))

    for approach in filtered["approach"].unique():

        approach_data = filtered[
            filtered["approach"] == approach
        ]

        plt.plot(
            approach_data["workers"],
            approach_data["time"],
            marker="o",
            label=approach
        )

    plt.title(
        f"Tempo Médio - {amount} Pokémons"
    )

    plt.xlabel("Workers")

    plt.ylabel("Tempo (segundos)")

    plt.legend()

    plt.grid(True)

    plt.savefig(
        f"{CHARTS_FOLDER}/average_{amount}.png"
    )

    plt.close()

print("Gráficos gerados com sucesso!")