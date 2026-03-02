import json
from app.config import client
from app.utils.helpers import clean_json_response

def generate_ai_feedback(frames, biomechanics):

    json_instruction = f"""
You are a professional pickleball coach.

Biomechanics measurements:
{biomechanics}

ONLY respond with valid JSON:
{{
  "overall_score": number,
  "strengths": [],
  "improvements": [],
  "drills": [],
  "metrics": {{
  "avg_knee_angle_deg": round(avg_knee_angle, 2),
    "avg_torso_angle_deg": round(avg_torso_angle, 2),
    "balance_score": round(balance_score, 2),
    "footwork_score": round(footwork_score, 2),
    "swing_consistency": round(swing_consistency, 2),
    "stability_index": round(stability_index, 2),
    "reaction_speed_score": round(reaction_score, 2),
    "explosiveness_score": round(explosiveness_score, 2)
  }}
}}
"""

    messages = [
        {
            "role": "user",
            "content": [{"type": "text", "text": json_instruction}]
            + [
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{frame}"}
                }
                for frame in frames
            ]
        }
    ]

    # response = client.chat.completions.create(
    #     model="gpt-4o",
    #     messages=messages,
    #     max_tokens=800
    # )
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        messages=messages,
        # contents="Hi!",
        # config={'system_instruction': 'Respond like a pirate.'}
    )
    content = response.choices[0].message.content
    cleaned = clean_json_response(content)

    return json.loads(cleaned)