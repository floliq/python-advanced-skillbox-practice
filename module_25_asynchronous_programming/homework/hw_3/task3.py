import asyncio
from pathlib import Path
from urllib.parse import urlsplit

import aiofiles
import aiohttp
from bs4 import BeautifulSoup

DEPTH = 3
URL = {"https://belarushockey.com/", "https://dzen.ru/"}
OUT_PATH = Path(__file__).parent / "links"

OUT_PATH.mkdir(exist_ok=True)


async def write_to_disk(domain: str, url: str):
    try:
        source_domain = urlsplit(url).netloc.replace("www.", "").replace(".", "_")
        file_path = OUT_PATH / f"{source_domain}"

        content = f"{domain}\n"

        async with aiofiles.open(file_path, mode="a", encoding="utf-8") as f:
            await f.write(content)

        print(f"Saved external domain: {domain} -> {file_path.name}")
    except Exception as e:
        print(f"Error saving domain {domain}: {e}")


async def get_url(client: aiohttp.ClientSession, url: str, depth: int):
    try:
        async with client.get(url) as response:
            if response.status != 200:
                return None

            result = await response.read()

            soup = BeautifulSoup(result, "html.parser")
            base_domain = urlsplit(url).netloc.replace("www.", "")
            links = soup.find_all("a")

            if links:
                for link in links:
                    href = link.get("href")
                    if href and href.startswith("http"):
                        href_domain = urlsplit(href).netloc.replace("www.", "")
                        if href_domain != base_domain:
                            print(f"Found external link: {href}")
                            await write_to_disk(href, url)

            depth -= 1
            if depth > 0:
                tasks = [get_url(client, url, depth) for url in URL]
                return await asyncio.gather(*tasks)
    except Exception as e:
        print(f"Error fetching {url}: {e}")
    return None


async def crawler():
    connector = aiohttp.TCPConnector(limit=10, ssl=False, force_close=True)

    async with aiohttp.ClientSession(
        timeout=aiohttp.ClientTimeout(100), connector=connector
    ) as client:
        tasks = [get_url(client, url, DEPTH) for url in URL]
        await asyncio.gather(*tasks)


def main():
    asyncio.run(crawler())


if __name__ == "__main__":
    main()
