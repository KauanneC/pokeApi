import time
import threading

from utils.pokemon import (
    get_pokemon_list,
    process_pokemon
)


def run_threading(limit, workers):

    start = time.time()

    pokemons = get_pokemon_list(limit)

    threads = []

    for pokemon in pokemons:

        thread = threading.Thread(
            target=process_pokemon,
            args=(pokemon,)
        )

        threads.append(thread)

        thread.start()

    for thread in threads:
        thread.join()

    end = time.time()

    total_time = end - start

    print(f"\nTempo threading: {total_time:.2f} segundos")

    return total_time