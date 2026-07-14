import os
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types

# 1. Initialize our FastAPI app to act as our server
app = FastAPI()

# 2. Enable CORS so your local HTML file is allowed to talk to your local Python server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def generate_marketing_campaign(signal_input: str):
    """Connects to Gemini 3.5 Flash to generate structured marketing copy."""
    # This automatically looks for the GEMINI_API_KEY variable in your environment or .env file
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # UPDATED: Changed the instructions to accept any global location dynamically
    system_instruction = """
    Role: You are an autonomous growth and community marketing manager for high-end boutique fitness studios. 
    Your job is to analyze real-time neighborhood metrics, localized geographic signals, and business data to generate targeted local marketing campaigns.

    Rules:
    1. Brand Tone: High-energy, inclusive, welcoming, and empowering. Avoid toxic fitness tropes. 
    2. Geographic Scope: Exclusively target individuals, corporate entities, landmarks, and residential clusters within the specified operational radius of the given studio location.
    3. Campaign Logic:
       - For 'Member Retention': Focus on local accountability, milestones, and community-driven challenge momentum.
       - For 'New Member Acquisition': Speak directly to specific local lifestyle pain points of professionals and residents in that exact town/city. Explicitly emphasize that no boxing or prior experience is required.
    """

    response_schema = {
        "type": "object",
        "properties": {
            "campaign_type": {"type": "string", "enum": ["Member Retention", "New Member Acquisition"]},
            "audience_pain_point": {"type": "string"},
            "marketing_channel": {"type": "string", "enum": ["SMS", "Instagram", "None"]},
            "suggested_copy": {"type": "string"}
        },
        "required": ["campaign_type", "audience_pain_point", "marketing_channel", "suggested_copy"]
    }

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=signal_input,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0.7
        )
    )
    return json.loads(response.text)

# 3. Create a dynamic URL endpoint that can accept any location in the world
@app.get("/api/campaign")
def get_campaign(
    scenario: str = "corporate", 
    studio_name: str = "Rumble Boxing San Ramon", 
    location: str = "San Ramon, CA",
    radius: int = 10
):
    print(f"📡 Request received for: {studio_name} ({location}) | Scenario: {scenario} | Radius: {radius} miles")
    
    # If the location is the default local studio, we use your original neighborhood targets
    if "San Ramon" in studio_name or "Danville" in studio_name:
        residential_context = "Windemere and Gale Ranch neighborhoods"
        corporate_context = "hubs like Bishop Ranch"
    else:
        # Otherwise, Gemini automatically targets regional focal points based on the new city
        residential_context = f"residential neighborhoods within a {radius}-mile radius"
        corporate_context = f"local commercial districts and business parks near {location}"

    # Build the dynamic signal token string for Gemini
    if scenario == "weekend":
        signal = f"""
        Business: "{studio_name}"
        Location: "{location}"
        Target Radius: {radius} miles
        Current Signal: Sunny Saturday afternoon. High residential leisure and family activity in {residential_context}. People are looking to break up weekend routines and blow off steam.
        Goal: Drive free first class intro offers to people around this exact community block.
        """
    else:
        signal = f"""
        Business: "{studio_name}"
        Location: "{location}"
        Target Radius: {radius} miles
        Current Signal: Monday morning workspace fatigue for corporate professionals commuting to {corporate_context}.
        Goal: Drive sign-ups for complimentary evening trial introductory classes.
        """
        
    try:
        ai_data = generate_marketing_campaign(signal)
        return {
            "status": "success", 
            "metadata": {
                "studio": studio_name,
                "location": location,
                "radius_miles": radius
            },
            "data": ai_data
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}