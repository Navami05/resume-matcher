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
    "software development": ["software development", "software solutions", "developed software"],
    "software design": ["software design", "solution design", "system design", "design, development"],
    "testing": ["testing", "unit tests", "pytest"],
    "problem solving": ["problem solving", "problem-solving"],
    "teamwork": ["teamwork", "collaboration", "collaborated", "collaboratively", "team player"],
    "requirements analysis": ["business requirements", "requirements analysis", "requirement gathering"],
    "artificial intelligence": ["artificial intelligence", "ai", "generative ai"],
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