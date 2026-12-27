from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from matcher.skills import extract_skills

SKILL_WEIGHT = 0.7


def text_similarity(a: str, b: str) -> float:
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    try:
        matrix = vectorizer.fit_transform([a, b])
    except ValueError:  # no usable words
        return 0.0
    return float(cosine_similarity(matrix[0], matrix[1])[0, 0])


def score(resume: str, job: str) -> dict:
    if not resume.strip() or not job.strip():
        raise ValueError("Resume and job description must not be empty")

    wanted = extract_skills(job)
    have = extract_skills(resume)
    similarity = text_similarity(resume, job)

    total = similarity
    if wanted:
        coverage = len(wanted & have) / len(wanted)
        total = SKILL_WEIGHT * coverage + (1 - SKILL_WEIGHT) * similarity

    return {
        "score": round(100 * total, 1),
        "matched": sorted(wanted & have),
        "missing": sorted(wanted - have),
    }