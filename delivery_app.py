import asyncio
import time
from pydantic import BaseModel, ValidationError, Field

class Delivery(BaseModel):
    item_name: str
    quantity:int = Field(gt=0, lt=10)
    price_per_item: float = Field(gt=0)

async def chef_work(item:str, duration:int):
    print(f"chef is preparing the item {item}")
    await asyncio.sleep(duration)
    print(f"chef has finished preparing the item {item} in {duration} seconds")

async def delivery_man():
    print("searching for the delivery man...")
    await asyncio.sleep(1)
    print("Delivery man found")

async def main():
    order_details={
        "item_name": "briyani",
        "quantity": 5,
        "price_per_item": 12.5
    }
    try:
        order = Delivery(**order_details)
        print(f"your order is accepted")
    except ValidationError as e:
        print("invalid order details")
        print(e)
        return
    start_time=time.time()
    await asyncio.gather(
        chef_work(order.item_name , order.quantity),
        delivery_man()
    )
    end_time=time.time()
    total_time=end_time - start_time
    print(f"total time to prepare your food is {total_time:.2f} seconds")
asyncio.run(main())        

    

