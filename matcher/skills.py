import re

SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "javascript": ["javascript"],
    "c++": ["c++"],
    "sql": ["sql"],
    "postgresql": ["postgresql", "postgres"],
    "react": ["react", "react.js", "reactjs"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "aws": ["aws", "amazon web services"],
    "git": ["git"],
    "linux": ["linux"],
    "machine learning": ["machine learning"],
}


def extract_skills(text: str) -> set[str]:
    text = text.lower()
    found = set()
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            pattern = rf"(?<![\w+#]){re.escape(alias)}(?![\w+#])"
            if re.search(pattern, text):
                found.add(skill)
    return found