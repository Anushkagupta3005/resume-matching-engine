# =============================================================================
# utils.py — Ranking utilities
# =============================================================================

def rank_candidates(similarities: dict, top_n: int = 3) -> dict:
    """
    Rank candidates per JD by cosine similarity score (descending).
    Ties are broken alphabetically by candidate name (ascending).

    Parameters
    ----------
    similarities : {jd_name: {candidate_name: score}}
    top_n        : number of top candidates to return (default 3)

    Returns
    -------
    {jd_name: [(candidate_name, score), ...]}  — length top_n
    """
    ranked = {}
    for jd_name, scores in similarities.items():
        sorted_candidates = sorted(
            scores.items(),
            key=lambda x: (-x[1], x[0])   # -score (desc), name (asc) for ties
        )
        ranked[jd_name] = sorted_candidates[:top_n]
    return ranked