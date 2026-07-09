import asyncio
from pydantic import BaseModel, ValidationError , Field

class karthik_ai(BaseModel):
    ai_instructions:str
    prompt:str = Field(min_length=10)

async def send_to_llm(prompt_package: karthik_ai):
    print("🤖 Packaging prompt data for the AI server...")
    print(f"🧠 [System Persona]: {prompt_package.ai_instructions}")
    print(f"💬 [User Input]: {prompt_package.prompt}")
    await asyncio.sleep(2)
    response_from_ai = "dummy response from AI server"
    return response_from_ai

async def main():
    ai_data={
        "ai_instructions": "You are a helpful assistant. and a professianal AI engineer. You will provide concise and accurate responses to user queries.",
        "prompt": "Please summarize the following text: 'The quick brown fox jumps over the lazy dog.'"
    }
    try:
        prompt_valid=karthik_ai(**ai_data)
        print("Prompt package validated successfully.")
    except ValidationError as e:
        print("Invalid prompt package data.")
        print(e)
        return
    
    ai_answer = await send_to_llm(prompt_valid)
    print(f"🤖 AI Response: {ai_answer}")
    
asyncio.run(main())    
