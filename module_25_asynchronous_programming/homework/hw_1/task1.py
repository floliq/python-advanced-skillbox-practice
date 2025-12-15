import asyncio
import time
from pathlib import Path

import aiohttp

URL = "https://cataas.com/cat"
CATS_WE_WANT = 100
OUT_PATH = Path(__file__).parent / "cats"
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()

# TODO Бывает так, что API сервиса ограничивает частоту запросов, тогда часть ответов могут приходить с кодом 429,
#  коды ответа, поэтому, надо всегда проверять. Для ограничения частоты запросов можно использовать Semaphore.
#  Аналогично и с задачей 2, только для процессов и потоков можно вводить ограничения количеством самих процессов
#  и потоков (указывать конкретное количество потоков и процессов в pool-ах)


async def get_cat(client: aiohttp.ClientSession, idx: int) -> bytes:
    async with client.get(URL) as response:
        print(response.status)
        result = await response.read()
        await write_to_disk(result, idx)


async def write_to_disk(content: bytes, id: int):
    file_path = "{}/{}.png".format(OUT_PATH, id)
    await asyncio.to_thread(_write_file_sync, file_path, content)


def _write_file_sync(file_path: str, content: bytes):
    with open(file_path, "wb") as f:
        f.write(content)


async def get_all_cats():
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*tasks)


def main():
    start = time.time()
    res = asyncio.run(get_all_cats())
    print(len(res))
    end = time.time()
    print(end - start)


if __name__ == "__main__":
    main()
