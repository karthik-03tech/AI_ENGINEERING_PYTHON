import asyncio
import  time
from pydantic  import BaseModel, ValidationError, Field
import httpx

class  department(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool
   # stu_id:int = Field(gt=0 , lt=1000)

async def student_name(stu_id:int):
    
   
    async with httpx.AsyncClient() as client:
        url = f"https://jsonplaceholder.typicode.com/todos/{stu_id}"
        print(f"🌐 Fetching live student details #{stu_id} from the internet...")
        await  asyncio.sleep(2)
        print(f"the student details are fetchend for  given id  {stu_id} in 2 seconds")
        response=await client.get(url)

        return response.json()
          
async def main():
    start_time=time.time()
    print("Starting the async fetch of student details...\n")

    all_students=await asyncio.gather(
        student_name(1),
        student_name(3),
        student_name(5)  
    )
    print("received data from the internet")

    for student in all_students:
        try: 
            validatedID= department(**student)
            print(f" validated student details: {validatedID.userId} & {validatedID.title}")
            end_time=time.time()
            total_time=end_time - start_time
            print(f"total time to fetch the student details is {total_time:.2f} seconds")
        except:
            print("internet data was corrupted or invalid")
            return None
        
asyncio.run(main())



    

