import asyncio
import time

async def fetch_response(user_name: str , delay: int):
    print(f"this user is  working {user_name} ")

    await asyncio.sleep(delay)
    print("receiving responses")

    print(f"response received {user_name} in {delay} seconds")


async def main():
        start_time=time.time()

        results=await asyncio.gather(
            fetch_response("karthik", 4),
            fetch_response("naveena", 2),
            fetch_response("ajay", 1)
        )
        print(f"collected results {results}")

        end_time=time.time()

        total_time=end_time - start_time

        print(f"total time for response is {total_time:.2f} seconds")

asyncio.run(main())
