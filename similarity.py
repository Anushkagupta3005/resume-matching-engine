# =============================================================================
# similarity.py — JD binary vectors + cosine similarity
# =============================================================================
# Rules (from problem sheet):
#   • JD vectors are BINARY (1 if skill appears in JD, 0 otherwise)
#   • JD vectors are built over the SAME shared vocabulary as resume vectors
#   • Skills in the JD not present in the vocabulary get 0 (no phantom dims)
#   • Cosine(A, B) = (A · B) / (|A| × |B|)
#       A = resume TF-IDF vector
#       B = JD binary vector
#       |A| = Euclidean norm of A
# =============================================================================

import math
from data import SKILL_ALIASES


def build_jd_vector(jd: dict, vocabulary: list) -> dict:
    """
    Build a binary vector for a job description over the shared vocabulary.

    Parameters
    ----------
    jd         : {"required": [...], "preferred": [...], "title": "..."}
    vocabulary : sorted list of canonical skills (from normalization step)

    Returns
    -------
    {skill: 0 or 1}  — 1 if the canonical form of a JD skill is in vocabulary
    """
    vector = {skill: 0 for skill in vocabulary}

    all_jd_skills = jd["required"] + jd["preferred"]
    for raw in all_jd_skills:
        token = raw.lower().strip()
        canonical = SKILL_ALIASES.get(token)
        if canonical is not None and canonical in vector:
            vector[canonical] = 1

    return vector


def compute_cosine_similarity(resume_vector: dict, jd_vector: dict,
                              vocabulary: list) -> float:
    """
    Cosine similarity between a resume TF-IDF vector and a JD binary vector.
    Both vectors must be defined over the same vocabulary.

    Returns a float in [0, 1].  Returns 0 if either norm is zero.
    """
    dot_product = sum(resume_vector[s] * jd_vector[s] for s in vocabulary)

    resume_norm = math.sqrt(sum(resume_vector[s] ** 2 for s in vocabulary))
    jd_norm     = math.sqrt(sum(jd_vector[s]     ** 2 for s in vocabulary))

    if resume_norm == 0 or jd_norm == 0:
        return 0.0

    return dot_product / (resume_norm * jd_norm)