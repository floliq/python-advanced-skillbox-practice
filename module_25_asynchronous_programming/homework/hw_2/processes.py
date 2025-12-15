import time
from pathlib import Path
from multiprocessing import Pool
import requests

URL = "https://cataas.com/cat"
CATS_WE_WANT = 100
OUT_PATH = Path(__file__).parent / "cats"
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()


def download_cat(id: int):
    response = requests.get(URL, timeout=15)
    print(response.status_code)

    if response.status_code == 200:
        file_path = OUT_PATH / f"{id}.png"
        with open(file_path, "wb") as f:
            f.write(response.content)


def get_all_cats():
    with Pool(processes=CATS_WE_WANT) as pool:
        pool.map(download_cat, range(CATS_WE_WANT))


def main():
    start = time.time()
    get_all_cats()
    end = time.time()
    print(end - start)


if __name__ == "__main__":
    main()
