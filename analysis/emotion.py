from transformers import pipeline
from collections import Counter
import numpy as np

classifier = pipeline(
    "text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=5,
    truncation=True
)

def analyze_emotion(sentences):
    sentence_emotions = []
    global_counter = Counter()

    results = classifier(sentences)

    for sent_result in results:
        filtered = {
            item["label"]: item["score"]
            for item in sent_result
            if item["score"] > 0.25
            and not (item["label"] == "neutral" and item["score"] < 0.6)
        }

        sentence_emotions.append(filtered)
        global_counter.update(filtered)

    if not global_counter:
        return {
            "distribution": {"neutral": 1.0},
            "dominant": "neutral",
            "intensity": "flat",
            "volatility": 0.0
        }

    total = sum(global_counter.values())
    distribution = {k: v / total for k, v in global_counter.items()}
    dominant = max(distribution, key=distribution.get)

    avg_strength = np.mean([
        max(sent.values()) for sent in sentence_emotions if sent
    ])

    if avg_strength < 0.4:
        intensity = "flat"
    elif avg_strength < 0.65:
        intensity = "moderate"
    else:
        intensity = "intense"

    shifts = []
    for i in range(len(sentence_emotions) - 1):
        a = sentence_emotions[i]
        b = sentence_emotions[i + 1]

        common = set(a.keys()) & set(b.keys())
        shift = sum(abs(a[k] - b[k]) for k in common)
        shifts.append(shift)

    volatility = float(np.mean(shifts)) if shifts else 0.0

    return {
        "distribution": distribution,
        "dominant": dominant,
        "intensity": intensity,
        "volatility": volatility
    }
