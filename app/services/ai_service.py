
import json
import time
from urllib import response
from google.genai import types
from pydantic import BaseModel, Field
from typing import List
from app.config import client

# # 1. Define a Pydantic schema for robust validation and internal documentation
# class BiomechanicsMetrics(BaseModel):
#     avg_knee_angle_deg: float = Field(description="The mean angle of the knees during the weight transfer phase.")
#     avg_torso_angle_deg: float = Field(description="The forward lean of the torso relative to the vertical axis.")
#     balance_score: float = Field(ge=0, le=10, description="Stability score from 0-10 based on center of gravity.")
#     footwork_score: float = Field(ge=0, le=10, description="Evaluation of step frequency and positioning.")
#     swing_consistency: float = Field(description="Variance in swing path across the provided frames.")
#     stability_index: float = Field(description="Overall kinetic chain stability.")
#     reaction_speed_score: float = Field(description="Time between ball entry and initiation of movement.")
#     explosiveness_score: float = Field(description="Power generation during the strike.")

# class TechnicalInsights(BaseModel):
#     kinetic_chain_efficiency: float = Field(description="Score (0-10) on energy transfer from legs to paddle.")
#     recovery_velocity: float = Field(description="Speed in m/s at which player returns to ready position.")
#     contact_zone_consistency: str = Field(description="Description of where the player consistently strikes the ball (e.g., 'too far back', 'ideal out-front').")
#     risk_of_injury: str = Field(description="Detection of high-stress movements like 'leading with the elbow' or 'locked knees'.")

# class PickleballFeedback(BaseModel):
#     overall_score: float
#     strengths: List[str] = Field(description="List of 3 specific technical strengths observed.")
#     improvements: List[str] = Field(description="3 actionable technical flaws to correct.")
#     drills: List[str] = Field(description="Specific pickleball drills to address the 'improvements'.")
#     metrics: BiomechanicsMetrics
#     Insights: TechnicalInsights

# def generate_ai_feedback(frames, biomechanics):
#     # System instruction defines the PERSONA and the GOAL
#     system_instruction = (
#         "You are an expert Pickleball Biomechanics Coach. "
#         "Analyze the visual sequence of frames alongside provided sensor data to "
#         "detect technical inefficiencies in the kinetic chain."
#     )

#     # Prepare prompt parts: Text + all Images
#     prompt_parts = [
#         f"Analyze these frames. Biomechanics measurements: {biomechanics}",
#     ]
    
#     for frame in frames:
#         # If frames are already bytes, pass directly. If base64, decode first.
#         prompt_parts.append(types.Part.from_bytes(data=frame, mime_type="image/jpeg"))

#     # 3. Call Gemini with explicit Schema
#     response = client.models.generate_content(
#         model="gemini-2.0-flash-lite",
#         contents=prompt_parts,
#         config=types.GenerateContentConfig(
#             system_instruction=system_instruction,
#             response_mime_type="application/json",
#             response_schema=PickleballFeedback, # Native schema enforcement
#             temperature=0.2, # Lower temperature = more precise data extraction
#         )
#     )
#     parsed_data = response.parsed
#     # With response_schema, response.parsed contains a validated object/dict
#     return parsed_data.model_dump()

from pydantic import BaseModel, Field, ConfigDict
from typing import List
from app.config import client

# --- 1. Sub-Models for Organization ---
class BasicMetrics(BaseModel):
    avg_knee_angle_deg: float
    avg_torso_angle_deg: float
    balance_score: float = Field(ge=0, le=10)
    # ... add your other original metrics here

class KineticInsights(BaseModel):
    sequence_score: float = Field(description="Score for Feet -> Hips -> Torso -> Paddle flow.")
    energy_leak_point: str = Field(description="Where is the player losing power?")
    hip_shoulder_separation: str = Field(description="Evaluation of torso coil.")

# --- 2. The Master Model ---
class FullPickleballAnalysis(BaseModel):
    # Add this config to allow extra fields and force serialization
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True
    )
    kinetic_chain: KineticInsights
    overall_score: float
    strengths: List[str]
    improvements: List[str]
    basic_metrics: BasicMetrics
    drills: List[str]

def generate_ai_feedback(frames, biomechanics):
    system_instruction = (
        "You are a Senior High-Performance Pickleball Biomechanics Specialist. "
        "Provide a comprehensive analysis including raw joint metrics AND "
        "high-level kinetic chain sequencing."
    )

    # 1. Unique ID to bust the cache
    request_id = time.time() 
    
    # 2. Simplified Prompt (Let the schema do the work)
    prompt_parts = [
        f"ID: {request_id}. Analyze pickleball biomechanics and kinetic chain flow.",
        f"Data: {biomechanics}"
    ]
    for i, frame in enumerate(frames):
        prompt_parts.append(f"Frame {i}:")
        prompt_parts.append(types.Part.from_bytes(data=frame, mime_type="image/jpeg"))

    # 3. High-Token Config
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=FullPickleballAnalysis,
        max_output_tokens=2048, # Essential for long JSON
        temperature=0.2
    )

    response = client.models.generate_content(
        model="gemini-2.0-flash-lite",
        contents=prompt_parts,
        config=config
    )
    print("Raw response text:", response.text)  # Debug: See the exact output from Gemini
    # Use the raw text bypass to be 100% sure we get every key
    return json.loads(response.text)
    # ai_feedback = extract_pickleball_feedback(response.text)
    # return ai_feedback

# def extract_pickleball_feedback(response_text: str) -> dict:
#     """
#     Explicitly parses and returns the analysis data, 
#     ensuring 'kinetic_chain' is treated as a priority object.
#     """
#     try:
#         # 1. Clean up potential Markdown formatting (Gemini sometimes adds ```json)
#         clean_text = response_text.replace("```json", "").replace("```", "").strip()
        
#         # 2. Parse raw JSON
#         data = json.loads(clean_text)
        
#         # 3. Explicitly structure the return to guarantee kinetic_chain exists
#         return {
#             "overall_score": data.get("overall_score", 0.0),
#             "kinetic_chain": data.get("kinetic_chain", {
#                 "sequence_score": 0.0,
#                 "energy_leak_point": "Analysis unavailable",
#                 "hip_shoulder_separation": "Not detected"
#             }),
#             "strengths": data.get("strengths", []),
#             "improvements": data.get("improvements", []),
#             "drills": data.get("drills", []),
#             "basic_metrics": data.get("basic_metrics", {})
#         }
#     except json.JSONDecodeError:
#         print("CRITICAL: Gemini output was not valid JSON.")
#         return {"error": "Failed to parse AI feedback"}

# --- How to use it in your main method ---
# ai_response = client.models.generate_content(...)
# ai_feedback = extract_pickleball_feedback(ai_response.text)