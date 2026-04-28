from fastapi import FastAPI
import google.generativeai as genai
from pydantic import BaseModel  
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class HistoryContent(BaseModel):
    title: str
    historical_summary: str
    video_script: str
    image_prompts: list[str]

# Paste your key from Step 3 inside the quotes below
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key);
model = genai.GenerativeModel(
    model_name='gemini-3-flash-preview',
    system_instruction=(
        "You are an expert Indian Historian and Content Creator. "
        "Your goal is to find little-known, emotionally gripping stories from Indian history. "
        "Always provide a title, a brief historical summary (use the key 'historical_summary'), a 60-second engaging video script, "
        "and 3 descriptive image prompts for AI generation. "
        "Format your output strictly as a JSON object."
    )
)

@app.get("/")
def home():
    return {"status": "The History Engine is running!"}

@app.get("/research", response_model=HistoryContent)
def get_story(topic: str):
   
    generation_config = {
        "response_mime_type": "application/json",
    }
    
    prompt = f"Research the following topic and provide structured content: {topic}"
    
    
    response = model.generate_content(
        prompt, 
        generation_config=generation_config
    )
    
    # We return the JSON string as a dictionary
    import json
    data = json.loads(response.text)
    return data