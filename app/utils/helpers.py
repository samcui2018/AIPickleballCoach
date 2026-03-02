import re
import numpy as np

def clean_json_response(content):
    cleaned = re.sub(r"```json", "", content)
    cleaned = re.sub(r"```", "", cleaned)
    return cleaned.strip()

def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine_angle = np.dot(ba, bc) / (
        np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6
    )

    angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0))
    return np.degrees(angle)