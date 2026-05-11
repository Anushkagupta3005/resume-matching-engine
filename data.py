# =============================================================================
# data.py — Resume & JD datasets + canonical SKILL_ALIASES
# Source: Redrob AI Campus Hackathon Problem Sheet
# =============================================================================

# ── Resume Dataset (10 candidates) ──────────────────────────────────────────

resumes = {
    "Arjun Sharma":   ["Pyhton", "MachineLearning", "SQL", "pandas", "numpy", "Deep-learning"],
    "Priya Nair":     ["JavaScrpit", "Reacts", "Node.JS", "MongoDb", "REST api", "HTML/CSS"],
    "Rahul Gupta":    ["Java", "Spring Boot", "MySql", "Microservices", "Docker", "kubernates"],
    "Sneha Patel":    ["Python", "TensorFlow", "Keras", "NLP", "BERT", "data-viz", "matplotlib"],
    "Vikram Singh":   ["C++", "Algoritms", "Data Structure", "competitive programming", "python"],
    "Ananya Krishnan":["javascript", "vue.js", "python", "flask", "PostgreSQL", "AWS", "CI/CD"],
    "Karan Mehta":    ["Python", "Sklearn", "XGboost", "feature engineering", "SQL", "tableau"],
    "Deepika Rao":    ["Java", "Android", "Kotlin", "Firebase", "REST", "UI/UX", "figma"],
    "Aditya Kumar":   ["Reactjs", "TypeScrpit", "GraphQL", "redux", "tailwind", "nodejs", "jest"],
    "Meera Iyer":     ["python", "R", "statistics", "ML", "regression", "clustering", "Power-BI"],
}

# ── Job Description Dataset (3 JDs from Korean tech companies) ───────────────

job_descriptions = {
    "JD-1": {
        "title": "Kakao (ML Engineer)",
        "required":  ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "SQL", "Data Visualization"],
        "preferred": ["NLP", "BERT", "Feature Engineering", "Statistics"],
    },
    "JD-2": {
        "title": "Naver (Backend Engineer)",
        "required":  ["Java", "Spring Boot", "MySQL", "PostgreSQL", "Microservices", "Docker", "Kubernetes"],
        "preferred": ["REST API", "CI/CD", "Redis"],
    },
    "JD-3": {
        "title": "Line (Frontend Engineer)",
        "required":  ["JavaScript", "React", "Vue", "TypeScript", "REST API", "HTML/CSS"],
        "preferred": ["Node.js", "GraphQL", "Redux", "Jest", "AWS"],
    },
}

# ── SKILL_ALIASES — use EXACTLY as provided in the problem sheet ─────────────
# Rules:
#   • Do NOT modify this mapping
#   • Do NOT add custom aliases
#   • Multi-word phrases must be matched before single-token lookup
#   • Tokens absent from this map must be discarded

SKILL_ALIASES = {
    # ── Languages ────────────────────────────────────────────────────────────
    "python":       "python",
    "pyhton":       "python",          # typo in dataset
    "java":         "java",
    "javascript":   "javascript",
    "javascrpit":   "javascript",      # typo in dataset
    "js":           "javascript",
    "typescript":   "typescript",
    "typescrpit":   "typescript",      # typo in dataset
    "c++":          "cpp",
    "cpp":          "cpp",
    "r":            "r",
    "kotlin":       "kotlin",

    # ── ML / Data ─────────────────────────────────────────────────────────────
    "machinelearning":    "machine_learning",
    "machine learning":   "machine_learning",
    "ml":                 "machine_learning",
    "sklearn":            "machine_learning",
    "deeplearning":       "deep_learning",
    "deep learning":      "deep_learning",
    "deep-learning":      "deep_learning",
    "tensorflow":         "tensorflow",
    "pytorch":            "pytorch",
    "keras":              "keras",
    "nlp":                "nlp",
    "bert":               "bert",
    "xgboost":            "xgboost",
    "feature engineering":"feature_engineering",
    "statistics":         "statistics",
    "stats":              "statistics",
    "regression":         "regression",
    "clustering":         "clustering",
    "data-viz":           "data_visualization",
    "data visualization": "data_visualization",
    "data viz":           "data_visualization",
    "matplotlib":         "data_visualization",
    "tableau":            "data_visualization",
    "power-bi":           "data_visualization",
    "power bi":           "data_visualization",
    "powerbi":            "data_visualization",
    "pandas":             "pandas",
    "numpy":              "numpy",

    # ── Web — Frontend ────────────────────────────────────────────────────────
    "react":    "react",
    "reacts":   "react",
    "reactjs":  "react",
    "vue":      "vue",
    "vue.js":   "vue",
    "vuejs":    "vue",
    "redux":    "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html":     "html_css",
    "css":      "html_css",
    "jest":     "jest",
    "graphql":  "graphql",

    # ── Web — Backend ─────────────────────────────────────────────────────────
    "node.js":    "nodejs",
    "nodejs":     "nodejs",
    "node js":    "nodejs",
    "flask":      "flask",
    "spring boot":"spring_boot",
    "springboot": "spring_boot",
    "rest api":   "rest_api",
    "rest":       "rest_api",
    "restapi":    "rest_api",
    "microservices": "microservices",

    # ── Databases ─────────────────────────────────────────────────────────────
    "sql":        "sql",
    "mysql":      "mysql",
    "mysq":       "mysql",
    "postgresql": "postgresql",
    "postgres":   "postgresql",
    "mongodb":    "mongodb",
    "redis":      "redis",

    # ── DevOps / Cloud ────────────────────────────────────────────────────────
    "docker":      "docker",
    "kubernetes":  "kubernetes",
    "kubernates":  "kubernetes",       # typo in dataset
    "k8s":         "kubernetes",
    "ci/cd":       "ci_cd",
    "cicd":        "ci_cd",
    "ci cd":       "ci_cd",
    "aws":         "aws",

    # ── Mobile ───────────────────────────────────────────────────────────────
    "android":  "android",
    "firebase": "firebase",

    # ── CS Fundamentals ───────────────────────────────────────────────────────
    "algorithms":             "algorithms",
    "algoritms":              "algorithms",        # typo in dataset
    "data structure":         "data_structures",
    "data structures":        "data_structures",
    "competitive programming":"competitive_programming",

    # ── Design ───────────────────────────────────────────────────────────────
    "ui/ux":  "ui_ux",
    "ui ux":  "ui_ux",
    "figma":  "figma",
}