import os
import asyncio
from pydantic import BaseModel, ValidationError, Field
import time
from google import genai
from google.genai import types

class karthiks_ai(BaseModel):
    ai_instructions:str
    prompt:str = Field(min_length=10)

async def ask_gemini(package:karthiks_ai):
    print("f opening connection to the Gemini AI server...")
    client=genai.Client()
    loop=asyncio.get_running_loop()

    def call_gemini():
        return client.models.generate_content(
            model='gemini-2.5-flash',
            contents=package.prompt,
            config=types.GenerateContentConfig(
                system_instruction=package.ai_instructions,
                temperature=0.7
            )
        )
    response=await loop.run_in_executor(None,call_gemini)
    return response.text

async def main():
    start_time=time.time()
    ai_data={
         "ai_instructions": "youre a helpfulful and very respectful asistant .",
        "prompt": "explain python."
    }
    try:
        valid_data=karthiks_ai(**ai_data)
        print("Prompt package validated successfully.")
    except ValidationError as e:
        print("Invalid prompt package data.")
        print(e)
        return
    
    try:
        ai_response = await ask_gemini(valid_data)
        print("\n✨ --- LIVE AI RESPONSE RECEIVED --- ✨")
        print(ai_response)
    except Exception as e:
        print("\n⏳ Google's servers are busy right now. Please wait a few moments and run the script again!")
    ai_response=await ask_gemini(valid_data)

    print(ai_response)

asyncio.run(main())