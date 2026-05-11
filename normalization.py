# =============================================================================
# normalization.py — Skill normalization + deduplication
# =============================================================================
# Rules (from problem sheet):
#   1. Split raw skill strings on commas (already done at data layer — each
#      list item is one skill token or phrase)
#   2. Lowercase + strip every token
#   3. Match MULTI-WORD phrases before single-token lookup
#   4. Apply SKILL_ALIASES
#   5. Discard tokens not present in the alias map
#   6. Deduplicate: each canonical skill appears at most once per resume
# =============================================================================

from data import SKILL_ALIASES


def normalize_skills(raw_skills: list) -> list:
    """
    Normalize a list of raw skill strings into canonical skill names.

    Multi-word entries (e.g. "Spring Boot", "feature engineering") are already
    individual items in the list.  We lowercase + strip, then do a direct
    SKILL_ALIASES lookup — that naturally honours multi-word phrases before any
    single-token fallback because the full token IS the lookup key.

    Returns a deduplicated list preserving first-occurrence order.
    """
    seen = {}          # canonical_skill -> True  (ordered dict trick)
    for raw in raw_skills:
        token = raw.lower().strip()
        canonical = SKILL_ALIASES.get(token)   # None if not in map → discard
        if canonical is not None and canonical not in seen:
            seen[canonical] = True

    return list(seen.keys())


def build_vocabulary(normalized_resumes: dict) -> list:
    """
    Build a shared vocabulary from all normalized + deduplicated resume skills.
    Sorted alphabetically — same order used for both TF-IDF and JD vectors.
    """
    all_skills = set()
    for skills in normalized_resumes.values():
        all_skills.update(skills)
    return sorted(all_skills)