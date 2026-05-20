import csv
import shutil
import os

from tabulate import tabulate

from sequential.sequential_download import run_sequential
from threading_version.threading_download import run_threading
from futures_version.futures_download import run_futures
from multiprocessing_version.multiprocessing_download import (
    run_multiprocessing
)

RESULTS_FILE = "results/results.csv"

POKEMON_AMOUNTS = [100, 500, 1000]

WORKERS = [2, 4, 8]

REPETITIONS = 5

table_results = []


def clear_images():

    if os.path.exists("images"):
        shutil.rmtree("images")

    os.makedirs("images")

def create_csv():

    with open(
        RESULTS_FILE,
        mode="w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
          "approach",
          "workers",
          "pokemons",
          "execution",
          "time"
        ])


def save_result(
    approach,
    workers,
    pokemons,
    execution,
    total_time
):

    rounded_time = round(total_time, 2)

    with open(
        RESULTS_FILE,
        mode="a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            approach,
            workers,
            pokemons,
            execution,
            rounded_time
        ])

    table_results.append([
        approach,
        workers,
        pokemons,
        execution,
        f"{rounded_time}s"
    ])


def render_final_table():

    print("\n")

    print(
        tabulate(
            table_results,
            headers=[
                "Approach",
                "Workers",
                "Pokemons",
                "Execution",
                "Time",
                "Average"
            ],
            tablefmt="grid"
        )
    )


def run_benchmarks():

    create_csv()

    print("\nExecutando benchmarks...\n")

    approaches = [
        ("sequential", run_sequential),
        ("threading", run_threading),
        ("futures", run_futures),
        ("multiprocessing", run_multiprocessing)
    ]

    for approach_name, approach_function in approaches:

        for amount in POKEMON_AMOUNTS:

            for workers in WORKERS:

                execution_times = []

                for execution in range(
                    1,
                    REPETITIONS + 1
                ):

                    clear_images()
                    
                    total_time = approach_function(
                        amount,
                        workers
                    )

                    execution_times.append(total_time)

                    save_result(
                        approach_name,
                        workers,
                        amount,
                        execution,
                        total_time
                    )

                average_time = (
                    sum(execution_times)
                    / len(execution_times)
                )

                save_result(
                    approach_name,
                    workers,
                    amount,
                    "AVERAGE",
                    average_time
                )

    render_final_table()

    print("\nBenchmark finalizado!")

if __name__ == "__main__":

    run_benchmarks()