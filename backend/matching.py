from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def recommend_top_k(user_skills_list, internships, k=3):
    """
    user_skills_list: list of strings
    internships: list of dicts with keys id,title,description,tags(list)
    returns list of {internship, score}
    """
    if len(internships) == 0:
        return []

    corpus = []
    for it in internships:
        text_parts = [it.get("title", ""), it.get("description", "")] + list(it.get("tags", []))
        corpus.append(" ".join([p for p in text_parts if p]))

    user_text = " ".join([s for s in user_skills_list if s])

    # Fit TF-IDF on internships + user to ensure shared vocab
    vectorizer = TfidfVectorizer().fit(corpus + [user_text])
    X = vectorizer.transform(corpus)
    u = vectorizer.transform([user_text])

    sims = cosine_similarity(u, X)[0]
    top_idx = np.argsort(sims)[::-1][:k]

    results = []
    for idx in top_idx:
        results.append({"internship": internships[idx], "score": float(sims[idx])})
    return results
