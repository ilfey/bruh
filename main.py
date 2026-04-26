
import asyncio

from client import Client
from methods import Search, Characters


async def main():
    async with Client() as client:
        req = Search()

        res = await client(req)

        print(res)



if __name__ == "__main__":
    asyncio.run(main())