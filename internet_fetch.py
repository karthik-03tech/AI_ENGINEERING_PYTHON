import asyncio
from pydantic import BaseModel, ValidationError
import httpx

class TodoItem(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool

async def fetch_todo_item(item_id: int):
    async with httpx.AsyncClient() as client:
        # FIX: Restored the full database address so the internet knows where to look!
        url = f"https://jsonplaceholder.typicode.com/todos/{item_id}"
        print(f"🌐 Fetching live Todo #{item_id} from the internet...")
        response = await client.get(url)

        raw_data = response.json()
        return raw_data

async def main():
    print("Starting the async fetch of Todo items...\n")

    all_raw_data = await asyncio.gather(
        fetch_todo_item(1),
        fetch_todo_item(3),
        fetch_todo_item(5)
    )

    print(f"\nAll raw data fetched from the internet. Total items: {len(all_raw_data)}")

    for raw_data in all_raw_data:
        try:
            validated = TodoItem(**raw_data)
            print(f"✅ Validated Todo Item: {validated.id} - {validated.title} ")
        except ValidationError as e:
            print("Internet data was corrupted or invalid")
            print(e)
            return None

asyncio.run(main())
