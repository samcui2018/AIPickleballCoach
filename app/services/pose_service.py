import base64
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python.vision import PoseLandmarker, PoseLandmarkerOptions, RunningMode
from app.utils.helpers import calculate_angle

# BaseOptions = python.BaseOptions

# def extract_biomechanics_from_base64(frames_base64):

#     model_path = "models/pose_landmarker_lite.task"

#     options = PoseLandmarkerOptions(
#         base_options=BaseOptions(model_asset_path=model_path),
#         running_mode=RunningMode.IMAGE
#     )

#     knee_angles = []
#     torso_angles = []

#     with PoseLandmarker.create_from_options(options) as landmarker:
#         for frame_b64 in frames_base64:

#             img_bytes = base64.b64decode(frame_b64)
#             np_arr = np.frombuffer(img_bytes, np.uint8)
#             frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

#             if frame is None:
#                 continue

#             mp_img = mp.Image(
#                 image_format=mp.ImageFormat.SRGB,
#                 data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#             )

#             result = landmarker.detect(mp_img)

#             if result.pose_landmarks:
#                 landmarks = result.pose_landmarks[0]

#                 hip = [landmarks[23].x, landmarks[23].y]
#                 knee = [landmarks[25].x, landmarks[25].y]
#                 ankle = [landmarks[27].x, landmarks[27].y]
#                 shoulder = [landmarks[11].x, landmarks[11].y]

#                 knee_angles.append(calculate_angle(hip, knee, ankle))
#                 torso_angles.append(calculate_angle(shoulder, hip, knee))

#     return {
#         "avg_knee_angle_deg": round(float(np.mean(knee_angles)), 2) if knee_angles else 0,
#         "avg_torso_angle_deg": round(float(np.mean(torso_angles)), 2) if torso_angles else 0
#     }

BaseOptions = python.BaseOptions

def extract_biomechanics_from_base64(frames_base64):

    model_path = "models/pose_landmarker_lite.task"

    options = PoseLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=model_path),
        running_mode=RunningMode.IMAGE
    )

    knee_angles = []
    torso_angles = []

    with PoseLandmarker.create_from_options(options) as landmarker:
        for frame_b64 in frames_base64:

            img_bytes = base64.b64decode(frame_b64)
            np_arr = np.frombuffer(img_bytes, np.uint8)
            frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

            if frame is None:
                continue

            mp_img = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            )

            result = landmarker.detect(mp_img)

            if result.pose_landmarks:
                landmarks = result.pose_landmarks[0]

                # Confidence filtering (IMPORTANT)
                if landmarks[23].visibility < 0.5 or landmarks[25].visibility < 0.5:
                    continue

                hip = [landmarks[23].x, landmarks[23].y]
                knee = [landmarks[25].x, landmarks[25].y]
                ankle = [landmarks[27].x, landmarks[27].y]
                shoulder = [landmarks[11].x, landmarks[11].y]

                knee_angle = calculate_angle(hip, knee, ankle)
                torso_angle = calculate_angle(shoulder, hip, knee)

                if 40 < knee_angle < 180:
                    knee_angles.append(knee_angle)

                if 20 < torso_angle < 160:
                    torso_angles.append(torso_angle)

    # If no valid data
    if not knee_angles or not torso_angles:
        return {
            "avg_knee_angle_deg": 0,
            "knee_angle_std": 0,
            "knee_rom": 0,
            "avg_torso_angle_deg": 0,
            "torso_angle_std": 0,
            "torso_rom": 0,
            "stability_index": 0
        }

    knee_mean = float(np.mean(knee_angles))
    knee_std = float(np.std(knee_angles))
    knee_rom = float(np.max(knee_angles) - np.min(knee_angles))

    torso_mean = float(np.mean(torso_angles))
    torso_std = float(np.std(torso_angles))
    torso_rom = float(np.max(torso_angles) - np.min(torso_angles))

    # Stability index (lower variability = better)
    stability_index = max(
        0,
        100 - ((knee_std + torso_std) * 2)
    )

    return {
        "avg_knee_angle_deg": round(knee_mean, 2),
        "knee_angle_std": round(knee_std, 2),
        "knee_rom": round(knee_rom, 2),
        "avg_torso_angle_deg": round(torso_mean, 2),
        "torso_angle_std": round(torso_std, 2),
        "torso_rom": round(torso_rom, 2),
        "stability_index": round(stability_index, 2)
    }
