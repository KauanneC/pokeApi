import time

from concurrent.futures import ThreadPoolExecutor

from utils.pokemon import (
    get_pokemon_list,
    process_pokemon
)


def run_futures(limit, workers=1):

    start = time.time()

    pokemons = get_pokemon_list(limit)

    with ThreadPoolExecutor(max_workers=workers) as executor:

        executor.map(process_pokemon, pokemons)

    end = time.time()

    total_time = end - start

    print(
        f"\nFutures ({workers} workers): "
        f"{total_time:.2f} segundos"
    )

    return total_time