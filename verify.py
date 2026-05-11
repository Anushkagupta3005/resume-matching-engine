# =============================================================================
# verify.py — Step-by-step manual validation of the full pipeline
# Run this to inspect intermediate values at every stage.
# Useful for F2F discussion and proving formula correctness.
# =============================================================================

import math
from data import resumes, job_descriptions, SKILL_ALIASES
from normalization import normalize_skills, build_vocabulary
from tfidf import compute_tfidf
from similarity import build_jd_vector, compute_cosine_similarity


def section(title):
    print(f"\n{'═' * 62}")
    print(f"  {title}")
    print('═' * 62)


# ─────────────────────────────────────────────────────────────────────────────
# 1. NORMALIZATION EDGE CASES
# ─────────────────────────────────────────────────────────────────────────────
section("NORMALIZATION EDGE CASES")

edge_cases = {
    "Sneha Patel — data-viz + matplotlib → same canonical (dedup)":
        ["data-viz", "matplotlib"],
    "Vikram Singh — 'Data Structure' (caps) → data_structures":
        ["Data Structure"],
    "Arjun Sharma — 'Pyhton' typo → python":
        ["Pyhton"],
    "Rahul Gupta — 'kubernates' typo → kubernetes":
        ["kubernates"],
    "Karan Mehta — 'Sklearn' → machine_learning (alias collapse)":
        ["Sklearn"],
    "Meera Iyer — single letter 'R' → r":
        ["R"],
    "Priya Nair — 'REST api' (mixed case) → rest_api":
        ["REST api"],
}

for desc, raw in edge_cases.items():
    result = normalize_skills(raw)
    print(f"\n  ▸ {desc}")
    print(f"    Input  : {raw}")
    print(f"    Output : {result}")

# ─────────────────────────────────────────────────────────────────────────────
# 2. NORMALIZED RESUMES + DEDUP COUNT
# ─────────────────────────────────────────────────────────────────────────────
section("NORMALIZED RESUMES — N (unique skill count after dedup)")

normalized_resumes = {n: normalize_skills(s) for n, s in resumes.items()}

for name, skills in normalized_resumes.items():
    raw_count = len(resumes[name])
    dedup_count = len(skills)
    flag = "  ← dedup reduced count" if dedup_count < raw_count else ""
    print(f"  {name:<20}  raw={raw_count}  N={dedup_count}{flag}")
    print(f"    {skills}")

# ─────────────────────────────────────────────────────────────────────────────
# 3. VOCABULARY
# ─────────────────────────────────────────────────────────────────────────────
section("VOCABULARY — 48 skills, alphabetically sorted")

vocabulary = build_vocabulary(normalized_resumes)
print(f"\n  Size: {len(vocabulary)}")
for i, skill in enumerate(vocabulary):
    print(f"  {i+1:>2}. {skill}")

# Confirm JD skills that fall outside the vocabulary (not scored)
section("JD SKILLS OUTSIDE VOCABULARY (correctly scored as 0)")

for jd_name, jd in job_descriptions.items():
    all_jd = jd["required"] + jd["preferred"]
    outside = []
    for raw in all_jd:
        token = raw.lower().strip()
        canonical = SKILL_ALIASES.get(token)
        if canonical and canonical not in vocabulary:
            outside.append(f"{raw} → {canonical}")
        elif not canonical:
            outside.append(f"{raw} → [not in SKILL_ALIASES, discarded]")
    if outside:
        print(f"\n  {jd_name} — {jd['title']}")
        for item in outside:
            print(f"    ✗  {item}")

# ─────────────────────────────────────────────────────────────────────────────
# 4. DOCUMENT FREQUENCY TABLE
# ─────────────────────────────────────────────────────────────────────────────
section("DOCUMENT FREQUENCY — df(skill) across 10 resumes")

df = {skill: 0 for skill in vocabulary}
for skills in normalized_resumes.values():
    for skill in skills:
        df[skill] += 1

print(f"\n  {'Skill':<28}  df   IDF = ln(10/df)")
print(f"  {'─'*28}  ──   {'─'*18}")
for skill in vocabulary:
    idf = math.log(10 / df[skill])
    print(f"  {skill:<28}  {df[skill]:<4} {idf:.6f}")

# ─────────────────────────────────────────────────────────────────────────────
# 5. MANUAL TF-IDF TRACE — Sneha Patel (JD-1 top match)
# ─────────────────────────────────────────────────────────────────────────────
section("MANUAL TF-IDF TRACE — Sneha Patel")

candidate = "Sneha Patel"
skills = normalized_resumes[candidate]
N = len(skills)
print(f"\n  Skills (N={N}): {skills}")
print(f"\n  {'Skill':<28}  TF=1/N     IDF=ln(10/df)   TF-IDF")
print(f"  {'─'*28}  {'─'*9}  {'─'*14}  {'─'*10}")

for skill in skills:
    tf  = 1 / N
    idf = math.log(10 / df[skill])
    tfidf = tf * idf
    print(f"  {skill:<28}  {tf:.6f}  {idf:.6f}      {tfidf:.6f}")

# ─────────────────────────────────────────────────────────────────────────────
# 6. MANUAL COSINE TRACE — Sneha Patel vs JD-1
# ─────────────────────────────────────────────────────────────────────────────
section("MANUAL COSINE SIMILARITY — Sneha Patel vs JD-1")

tfidf_vectors = compute_tfidf(normalized_resumes, vocabulary)
jd_vectors    = {jn: build_jd_vector(jd, vocabulary)
                 for jn, jd in job_descriptions.items()}

rv = tfidf_vectors["Sneha Patel"]
jv = jd_vectors["JD-1"]

active_jd = [s for s in vocabulary if jv[s] == 1]
print(f"\n  JD-1 active skills ({len(active_jd)}): {active_jd}")
print(f"\n  {'Skill':<28}  Resume TF-IDF   JD binary   product")
print(f"  {'─'*28}  {'─'*13}  {'─'*9}  {'─'*10}")

dot = 0
for skill in vocabulary:
    r_val = rv[skill]
    j_val = jv[skill]
    prod  = r_val * j_val
    dot  += prod
    if r_val > 0 or j_val > 0:
        print(f"  {skill:<28}  {r_val:.6f}       {j_val}          {prod:.6f}")

norm_r = math.sqrt(sum(v**2 for v in rv.values()))
norm_j = math.sqrt(sum(v**2 for v in jv.values()))
cosine = dot / (norm_r * norm_j)

print(f"\n  Dot product (A · B)      = {dot:.6f}")
print(f"  Resume norm |A|          = {norm_r:.6f}")
print(f"  JD norm |B| = √{len(active_jd)}         = {norm_j:.6f}")
print(f"  Cosine = {dot:.6f} / ({norm_r:.6f} × {norm_j:.6f})")
print(f"         = {cosine:.6f}  →  rounded: {cosine:.2f}")

# ─────────────────────────────────────────────────────────────────────────────
# 7. FULL SIMILARITY MATRIX
# ─────────────────────────────────────────────────────────────────────────────
section("FULL COSINE SIMILARITY MATRIX")

candidates = list(normalized_resumes.keys())
jd_names   = list(job_descriptions.keys())

# Header
header = f"  {'Candidate':<22}" + "".join(f"{jn:>10}" for jn in jd_names)
print(f"\n{header}")
print(f"  {'─'*22}" + "─"*30)

for cname in candidates:
    row = f"  {cname:<22}"
    for jn in jd_names:
        score = compute_cosine_similarity(
            tfidf_vectors[cname], jd_vectors[jn], vocabulary
        )
        row += f"{score:>10.4f}"
    print(row)

# ─────────────────────────────────────────────────────────────────────────────
# 8. FINAL ANSWER
# ─────────────────────────────────────────────────────────────────────────────
section("FINAL ANSWER — Top 3 per JD")

print()
for jn, jd in job_descriptions.items():
    scores  = {c: compute_cosine_similarity(tfidf_vectors[c], jd_vectors[jn], vocabulary)
               for c in candidates}
    ranked  = sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:3]
    result  = ", ".join(f"{n}({s:.2f})" for n, s in ranked)
    print(f"  {jn} — {jd['title']}")
    print(f"  {result}\n")

print("═" * 62)