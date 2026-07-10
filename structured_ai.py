import os
import asyncio
from pydantic import BaseModel, Field, ValidationError
from google import genai
from google.genai import types


class UniversityDeptInfo(BaseModel):
    dept_name: str = Field(description="The formal name of the college department")
    hod_name: str = Field(description="The full name of the Head of Department")
    total_students: int = Field(description="An estimate of student counts between 50 and 500")


async def get_structured_dept_data(user_query: str):
    print("📡 Requesting structured JSON from Gemini...")
    client = genai.Client()
    loop = asyncio.get_running_loop()

    def call_gemini():
        return client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_query,
            config=types.GenerateContentConfig(
                system_instruction="Extract or generate university department data based on the user request.",
                
                response_mime_type="application/json",
                response_schema=UniversityDeptInfo,
                temperature=0.2 # Lower temperature makes the AI follow rules much better
            )
        )

    response = await loop.run_in_executor(None, call_gemini)
    return response.text


async def main():
   
    user_prompt = "Tell me about the Computer Science department headed by Dr. Alan Turing with 250 pupils."
    
    try:
        raw_json_string = await get_structured_dept_data(user_prompt)
        print("\n📥 Raw JSON Received From AI Server:")
        print(raw_json_string)
        
        clean_object = UniversityDeptInfo.model_validate_json(raw_json_string)
        
        print("\n✅ Verification Success! We can now read it like standard code:")
        print(f"🏢 Department: {clean_object.dept_name}")
        print(f"👨‍🏫 HOD Name:  {clean_object.hod_name}")
        print(f"👥 Students:  {clean_object.total_students}")
        
    except Exception as e:
        print("\n⏳ Server busy or validation failed. Please try again.")
        print(e)

asyncio.run(main())
