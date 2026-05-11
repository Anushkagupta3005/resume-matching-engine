# Resume Matching Engine
**Redrob AI Campus Hackathon — Individual Submission**

A from-scratch resume matching system that normalizes noisy skill data, computes TF-IDF vectors, and ranks candidates against job descriptions using cosine similarity — built with zero external libraries.

---

## Final Results

| JD | Company & Role | Top 3 Candidates |
|---|---|---|
| JD-1 | Kakao · ML Engineer | Sneha Patel (0.57), Karan Mehta (0.53), Arjun Sharma (0.40) |
| JD-2 | Naver · Backend Engineer | Rahul Gupta (0.81), Ananya Krishnan (0.28), Deepika Rao (0.19) |
| JD-3 | Line · Frontend Engineer | Aditya Kumar (0.67), Priya Nair (0.58), Ananya Krishnan (0.35) |

---

## Project Structure

```
resume_engine/
├── data.py            # Datasets (resumes, JDs) + complete SKILL_ALIASES map
├── normalization.py   # Skill normalization, deduplication, vocabulary builder
├── tfidf.py           # TF-IDF vector computation over shared vocabulary
├── similarity.py      # JD binary vectors + cosine similarity
├── utils.py           # Candidate ranking with tie-breaking
└── main.py            # Orchestrates all 6 pipeline steps with validated output
```

---

## How to Run

```bash
python main.py
# or
python3 main.py
```

No pip installs needed. Uses only Python's built-in `math` module.

---

## Pipeline — 6 Steps

### Step 1 & 2 · Normalize + Deduplicate Skills

Each raw skill token is lowercased, stripped, and looked up in `SKILL_ALIASES`. Tokens not present in the map are **discarded**. Multi-word phrases (e.g. `"Spring Boot"`, `"feature engineering"`) are matched as whole phrases since they arrive as individual list items. Duplicates are removed using `dict.fromkeys()` — deterministic, order-preserving.

```
Raw:          "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"
Normalized:   ['python', 'machine_learning', 'sql', 'pandas', 'numpy', 'deep_learning']
```

### Step 3 · Build Shared Vocabulary

All canonical skills across all 10 resumes are collected into a single vocabulary, sorted alphabetically. This gives **48 unique skills** and guarantees every vector has the same dimensions — required for correct cosine similarity.

### Step 4 · TF-IDF Vectors

Computed for resumes only (never for JDs). Uses the exact formulas from the problem sheet:

```
TF(skill, resume)  =  1 / N
    N = total unique skills in the resume after deduplication

IDF(skill)  =  ln( 10 / df(skill) )
    df(skill) = number of resumes containing the skill
    Natural log · No smoothing · Total corpus = 10 resumes

TF-IDF  =  TF × IDF
```

Every vector is defined over the full 48-skill vocabulary (zeros for absent skills).

### Step 5 · JD Binary Vectors

Each job description is converted into a binary vector over the **same vocabulary**. Required and preferred skills are both included. A skill gets value `1` if its canonical form exists in the vocabulary, `0` otherwise.

### Step 6 · Cosine Similarity + Ranking

```
Cosine(A, B)  =  (A · B) / (|A| × |B|)
    A = Resume TF-IDF vector
    B = JD binary vector
    |A| = Euclidean norm of A
```

Candidates are ranked per JD by score descending. Ties broken alphabetically by candidate name.

---

## Key Design Decisions

**Why `dict.fromkeys()` for dedup instead of `set()`**
`set()` gives non-deterministic ordering. `dict.fromkeys()` deduplicates while preserving insertion order — critical for reproducibility.

**Why vocabulary must be shared**
Without a fixed shared vocabulary, each resume vector has different keys. The dot product in cosine similarity would miss overlapping skills entirely, producing wrong scores.

**Why zeros for absent skills matter**
The Euclidean norm `|A|` is computed over all 48 dimensions. Including zeros correctly penalises resumes with many skills that don't match a JD.

**Why JD vectors use the same vocabulary**
JD skills that have no representation in any resume contribute nothing to any dot product. Constraining JD vectors to the resume vocabulary keeps `|B|` clean and scores meaningful.

---

## Normalization Coverage

The `SKILL_ALIASES` map handles 80+ raw tokens across 8 categories:

| Category | Examples handled |
|---|---|
| Languages | `pyhton`, `javascrpit`, `typescrpit`, `js`, `r`, `c++` |
| ML / Data | `machinelearning`, `deep-learning`, `sklearn`, `power-bi`, `matplotlib`, `tableau` |
| Frontend | `reacts`, `reactjs`, `vue.js`, `html/css` |
| Backend | `node.js`, `spring boot`, `rest api`, `rest` |
| Databases | `mysq`, `postgres`, `mongodb` |
| DevOps | `kubernates`, `k8s`, `ci/cd`, `cicd` |
| CS Fundamentals | `algoritms`, `data structure` |
| Design | `ui/ux`, `figma` |

---

## Libraries Used

| Library | Purpose |
|---|---|
| `math` (stdlib) | `math.log()` for IDF, `math.sqrt()` for norms |

No external libraries (numpy, pandas, scikit-learn) were used — per competition rules.
