# =============================================================================
# tfidf.py — TF-IDF vector construction
# =============================================================================
# Formulas (from problem sheet):
#
#   TF(skill, resume) = 1 / N
#       where N = total unique skills in the resume (after deduplication)
#
#   IDF(skill) = ln(10 / df(skill))
#       where df(skill) = number of resumes that contain the skill
#       Total corpus size = 10 resumes  |  Natural log  |  No smoothing
#
#   TF-IDF(skill, resume) = TF × IDF
#
# Notes:
#   • Vectors are defined over the shared vocabulary — every dimension present
#   • Skills absent from a resume get TF-IDF = 0.0
#   • External libraries are NOT used (pure math module only)
# =============================================================================

import math


def compute_tfidf(normalized_resumes: dict, vocabulary: list) -> dict:
    """
    Compute TF-IDF vectors for all resumes over the shared vocabulary.

    Parameters
    ----------
    normalized_resumes : {candidate_name: [canonical_skill, ...]}
    vocabulary         : sorted list of all canonical skills across all resumes

    Returns
    -------
    {candidate_name: {skill: tfidf_score, ...}}
        Every skill in vocabulary is present; zero if skill absent from resume.
    """
    total_resumes = len(normalized_resumes)       # = 10

    # ── Document frequency: how many resumes contain each vocabulary skill ──
    df = {skill: 0 for skill in vocabulary}
    for skills in normalized_resumes.values():
        for skill in skills:
            if skill in df:
                df[skill] += 1

    # ── Build TF-IDF vector for each resume ─────────────────────────────────
    tfidf_vectors = {}
    for name, skills in normalized_resumes.items():
        N = len(skills)                           # unique skills after dedup
        vector = {}
        skill_set = set(skills)                   # O(1) membership test

        for skill in vocabulary:
            if skill in skill_set:
                tf  = 1 / N
                idf = math.log(total_resumes / df[skill])
                vector[skill] = tf * idf
            else:
                vector[skill] = 0.0

        tfidf_vectors[name] = vector

    return tfidf_vectors