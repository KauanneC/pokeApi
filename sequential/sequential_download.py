import time

from utils.pokemon import (
    get_pokemon_list,
    process_pokemon
)


def run_sequential(limit, workers=1):

    start = time.time()

    pokemons = get_pokemon_list(limit)

    for pokemon in pokemons:
        process_pokemon(pokemon)

    end = time.time()

    total_time = end - start

    print(f"\nTempo total: {total_time:.2f} segundos")

    return total_time