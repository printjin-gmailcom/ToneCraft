from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import re

model = SentenceTransformer("all-MiniLM-L6-v2")

DISCOURSE_MARKERS = [
    "however",
    "therefore",
    "as a result",
    "in contrast",
    "for example",
    "for instance",
    "looking back",
    "this suggests",
    "as a consequence",
    "on the other hand",
    "moreover",
    "furthermore",
    "in addition"
]

def discourse_bonus(sentences):
    count = 0
    for s in sentences:
        s_lower = s.lower()
        for marker in DISCOURSE_MARKERS:
            if re.search(rf"\b{marker}\b", s_lower):
                count += 1
                break
    return min(0.1, count * 0.03)

def topic_drift_score(embeddings):
    center = np.mean(embeddings, axis=0)
    sims = []
    for emb in embeddings:
        sim = cosine_similarity([emb], [center])[0][0]
        sims.append(sim)
    return np.std(sims)

def coherence_score(sentences):
    if len(sentences) < 2:
        return 1.0

    embeddings = model.encode(sentences)

    local_scores = []
    for i in range(len(embeddings) - 1):
        sim = cosine_similarity(
            [embeddings[i]],
            [embeddings[i + 1]]
        )[0][0]
        local_scores.append(sim)

    local_scores = np.array(local_scores)

    local_mean = np.mean(local_scores)
    local_std = np.std(local_scores)
    local_min = np.min(local_scores)

    global_embedding = np.mean(embeddings, axis=0)

    global_scores = []
    for emb in embeddings:
        sim = cosine_similarity(
            [emb],
            [global_embedding]
        )[0][0]
        global_scores.append(sim)

    global_mean = np.mean(global_scores)

    base_coherence = (
        0.35 * local_mean +
        0.45 * global_mean +
        0.2 * local_min 
    ) - 0.5 * local_std

    bonus = discourse_bonus(sentences)

    topic_drift = topic_drift_score(embeddings)
    if topic_drift > 0.18:
        base_coherence -= 0.1

    coherence = base_coherence + bonus

    return float(np.clip(coherence, 0.0, 1.0))
