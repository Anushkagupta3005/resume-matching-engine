# =============================================================================
# main.py — Resume Matching Engine
# Redrob AI Campus Hackathon
# =============================================================================
# Pipeline (6 steps per problem sheet):
#   1. Normalize Skills     — lowercase, alias mapping, discard unknowns
#   2. Deduplicate Skills   — each canonical skill once per resume
#   3. Build Vocabulary     — sorted, shared across resumes + JDs
#   4. Compute TF-IDF       — formula: TF=1/N, IDF=ln(10/df), no smoothing
#   5. Build JD Vectors     — binary, over same vocabulary
#   6. Cosine Similarity    — rank top-3 per JD, ties broken alphabetically
# =============================================================================

from data        import resumes, job_descriptions
from normalization import normalize_skills, build_vocabulary
from tfidf       import compute_tfidf
from similarity  import build_jd_vector, compute_cosine_similarity
from utils       import rank_candidates


def separator(title: str = "") -> None:
    line = "─" * 60
    print(f"\n{line}")
    if title:
        print(f"  {title}")
        print(line)


# ─────────────────────────────────────────────────────────────────────────────
# STEP 1 + 2 · Normalize + Deduplicate
# ─────────────────────────────────────────────────────────────────────────────
separator("STEP 1 & 2 — Normalized + Deduplicated Resumes")

normalized_resumes = {
    name: normalize_skills(skills)
    for name, skills in resumes.items()
}

for name, skills in normalized_resumes.items():
    print(f"  {name:<20} → {skills}")


# ─────────────────────────────────────────────────────────────────────────────
# STEP 3 · Build Shared Vocabulary
# ─────────────────────────────────────────────────────────────────────────────
separator("STEP 3 — Shared Vocabulary (alphabetically sorted)")

vocabulary = build_vocabulary(normalized_resumes)
print(f"  Total unique skills : {len(vocabulary)}")
print(f"  {vocabulary}")


# ─────────────────────────────────────────────────────────────────────────────
# STEP 4 · Compute TF-IDF
# ─────────────────────────────────────────────────────────────────────────────
separator("STEP 4 — TF-IDF Vectors (non-zero entries only)")

tfidf_vectors = compute_tfidf(normalized_resumes, vocabulary)

for name, vector in tfidf_vectors.items():
    non_zero = {s: round(v, 4) for s, v in vector.items() if v > 0}
    print(f"  {name:<20} → {non_zero}")


# ─────────────────────────────────────────────────────────────────────────────
# STEP 5 · Build JD Binary Vectors
# ─────────────────────────────────────────────────────────────────────────────
separator("STEP 5 — JD Binary Vectors (active skills only)")

jd_vectors = {
    jd_name: build_jd_vector(jd, vocabulary)
    for jd_name, jd in job_descriptions.items()
}

for jd_name, jd in job_descriptions.items():
    active = [s for s, v in jd_vectors[jd_name].items() if v == 1]
    print(f"  {jd_name} — {jd['title']}")
    print(f"    Active skills ({len(active)}) : {active}")


# ─────────────────────────────────────────────────────────────────────────────
# STEP 6 · Cosine Similarity + Ranking
# ─────────────────────────────────────────────────────────────────────────────
separator("STEP 6 — Cosine Similarity (all candidates)")

similarities = {}
for jd_name, jd_vector in jd_vectors.items():
    similarities[jd_name] = {}
    for candidate, resume_vector in tfidf_vectors.items():
        score = compute_cosine_similarity(resume_vector, jd_vector, vocabulary)
        similarities[jd_name][candidate] = score

# Print full similarity table for validation
for jd_name, jd in job_descriptions.items():
    print(f"\n  {jd_name} — {jd['title']}")
    all_scores = sorted(similarities[jd_name].items(), key=lambda x: (-x[1], x[0]))
    for name, score in all_scores:
        print(f"    {name:<20}  {score:.4f}")


# ─────────────────────────────────────────────────────────────────────────────
# FINAL OUTPUT — Top-3 per JD
# ─────────────────────────────────────────────────────────────────────────────
ranked_candidates = rank_candidates(similarities, top_n=3)

separator("FINAL RANKINGS — Top 3 Candidates per JD")
print()

for jd_name, candidates in ranked_candidates.items():
    title = job_descriptions[jd_name]["title"]
    result_line = ", ".join(f"{name}({score:.2f})" for name, score in candidates)
    print(f"  {jd_name} — {title}")
    print(f"  {result_line}")
    print()

print("─" * 60)