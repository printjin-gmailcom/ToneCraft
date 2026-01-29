import math

def normalize_emotion_input(emotion_result):
    if not emotion_result:
        return {"neutral": 1.0}

    sample_value = next(iter(emotion_result.values()))

    if isinstance(sample_value, (int, float)):
        return emotion_result

    if isinstance(sample_value, dict) and "score" in sample_value:
        return {k: v["score"] for k, v in emotion_result.items()}

    return {"neutral": 1.0}


def emotion_entropy(emotions):
    entropy = 0.0
    for p in emotions.values():
        entropy -= p * math.log(p + 1e-8)
    return entropy


def dominant_emotion(emotions):
    return max(emotions.items(), key=lambda x: x[1])[0]


def emotion_intensity(emotions):
    max_score = max(emotions.values())
    if max_score < 0.4:
        return "flat"
    elif max_score > 0.75:
        return "intense"
    else:
        return "moderate"


def generate_feedback(emotion_result, coherence):
    feedback = []

    emotions = normalize_emotion_input(emotion_result)

    dominant = dominant_emotion(emotions)
    entropy = emotion_entropy(emotions)
    volatility = entropy
    intensity = emotion_intensity(emotions)

    if coherence < 0.3:
        feedback.append(
            "The writing reads more like a collection of thoughts than a unified argument."
        )
    elif coherence < 0.5:
        feedback.append(
            "The essay shows an emerging structure, but clearer transitions would strengthen its flow."
        )
    elif coherence < 0.7:
        feedback.append(
            "The ideas are generally well connected and develop in a logical progression."
        )
    else:
        feedback.append(
            "The structure is highly consistent, though some repetition may reduce impact."
        )

    if volatility > 1.2:
        feedback.append(
            "The emotional tone changes sharply between sentences, which may distract readers."
        )
    elif volatility < 0.6:
        feedback.append(
            "The emotional tone is stable and easy to follow."
        )

    if intensity == "flat":
        feedback.append(
            "The writing feels emotionally restrained and may benefit from stronger emphasis."
        )
    elif intensity == "intense":
        feedback.append(
            "The emotional intensity is strong; consider whether it matches the essay’s purpose."
        )

    if coherence < 0.35 and entropy > 1.2:
        feedback.append(
            "The essay lacks a clear central theme, and emotional shifts further weaken coherence."
        )
    elif coherence < 0.35:
        feedback.append(
            "Ideas appear scattered, making it difficult to identify a clear main point."
        )
    elif entropy > 1.2:
        feedback.append(
            "While the logical structure is present, emotional fluctuations may distract the reader."
        )

    feedback.append(
        f"The dominant emotional tone of the essay is '{dominant}', which shapes the reader’s overall impression."
    )

    return feedback
