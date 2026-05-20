import os
import requests
import urllib3
import time
import requests

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://pokeapi.co/api/v2/pokemon"


def get_pokemon_list(limit):

    response = requests.get(
        f"{BASE_URL}?limit={limit}",
        verify=False
    )

    data = response.json()

    return data["results"]


def get_pokemon_details(url):

    retries = 3

    for attempt in range(retries):

        try:

            response = requests.get(
                url,
                verify=False,
                timeout=15
            )

            return response.json()

        except requests.exceptions.RequestException:

            if attempt < retries - 1:

                time.sleep(2)

            else:

                raise


def download_image(image_url):

    retries = 3

    for attempt in range(retries):

        try:

            response = requests.get(
                image_url,
                verify=False,
                timeout=15
            )

            return response.content

        except requests.exceptions.RequestException:

            if attempt < retries - 1:

                time.sleep(2)

            else:

                raise


def save_image(content, path):

    with open(path, "wb") as file:
        file.write(content)


def process_pokemon(pokemon):

    try:

        name = pokemon["name"]
        url = pokemon["url"]

        details = get_pokemon_details(url)

        image_url = details["sprites"]["front_default"]

        if image_url is None:
            return

        image_content = download_image(image_url)

        os.makedirs("images", exist_ok=True)

        image_path = f"images/{name}.png"

        save_image(image_content, image_path)

    except Exception:
        pass