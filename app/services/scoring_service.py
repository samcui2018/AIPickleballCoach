
from app.services.pose_service import extract_biomechanics_from_base64
from app.services.ai_service import generate_ai_feedback

# def analyze_frames(frames, max_frames=10):

#     frames_to_send = frames[:max_frames]

#     biomechanics = extract_biomechanics_from_base64(frames_to_send)
#     performance_scores = compute_performance_scores(biomechanics)
# # 4️⃣ Compute overall score
#     overall_score = (
#         0.4 * performance_scores["balance_score"] +
#         0.6 * performance_scores["stability_score"]
#     )
#      # 3️⃣ Merge dictionaries
#     metrics = {**biomechanics, **performance_scores, "overall_score": round(overall_score, 2)}
#     # return {
#     #     "overall_score": round(overall_score, 2),
#     #     "metrics": metrics
#     # }
#     feedback = generate_ai_feedback(frames_to_send, metrics)

#     if "metrics" in feedback:
#         feedback["metrics"].update(biomechanics)

#     return feedback
def analyze_frames(frames, max_frames=10):

    # 1️⃣ Limit frames
    frames_to_send = frames[:max_frames]

    # 2️⃣ Extract raw biomechanics
    biomechanics = extract_biomechanics_from_base64(frames_to_send)

    # 3️⃣ Compute performance scores from biomechanics
    performance_scores = compute_performance_scores(biomechanics)

    # 4️⃣ Compute overall score (weighted)
    overall_score = (
        0.4 * performance_scores["balance_score"] +
        0.6 * performance_scores["stability_score"]
    )

    overall_score = round(max(1, min(10, overall_score)), 2)

    # 5️⃣ Merge all structured metrics
    metrics = {
        **biomechanics,
        **performance_scores
    }

    # 6️⃣ Generate AI feedback USING structured metrics
    ai_feedback = generate_ai_feedback(frames_to_send, metrics)

    # 7️⃣ Return final structured response (backend controls numbers)
    return {
        "overall_score": overall_score,
        "metrics": metrics,
        "kinetic_chain": ai_feedback.get("kinetic_chain", {}), # 👈 ADD THIS LINE
        "strengths": ai_feedback.get("strengths", []),
        "improvements": ai_feedback.get("improvements", []),
        "drills": ai_feedback.get("drills", [])
    }
def compute_performance_scores(biomech_metrics):

    torso_std = biomech_metrics["torso_angle_std"]
    knee_std = biomech_metrics["knee_angle_std"]

    # Balance score (low variability = better)
    balance_score = 10 - (torso_std / 5)
    balance_score = max(1, min(10, balance_score))

    # Stability score (combine both)
    stability_score = 10 - ((torso_std + knee_std) / 8)
    stability_score = max(1, min(10, stability_score))

    return {
        "balance_score": round(balance_score, 2),
        "stability_score": round(stability_score, 2)
    }
