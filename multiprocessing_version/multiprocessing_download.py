import time

from multiprocessing import Pool

from utils.pokemon import (
    get_pokemon_list,
    process_pokemon
)


def run_multiprocessing(limit, workers=1):

    start = time.time()

    pokemons = get_pokemon_list(limit)

    with Pool(processes=workers) as pool:

        pool.map(process_pokemon, pokemons)

    end = time.time()

    total_time = end - start

    print(
        f"\nMultiprocessing ({workers} workers): "
        f"{total_time:.2f} segundos"
    )

    return total_time