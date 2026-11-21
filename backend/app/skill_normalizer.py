"""
Skill Equivalency and Normalization Engine
Provides canonical taxonomy, aliases, abbreviations, related skills, and prerequisites.
"""

from typing import Dict, List, Set, Optional

# Canonical skills with category, aliases, related skills, and prerequisites
SKILL_TAXONOMY: Dict[str, Dict] = {
    # Programming Languages
    "Python": {
        "category": "Programming Languages",
        "aliases": ["python", "python3", "py", "python 3"],
        "related": ["Pandas", "NumPy", "FastAPI", "Django", "Flask", "Machine Learning"],
        "prerequisites": []
    },
    "C++": {
        "category": "Programming Languages",
        "aliases": ["c++", "cpp", "c plus plus", "c/c++"],
        "related": ["C", "Embedded Systems", "Data Structures", "Algorithms"],
        "prerequisites": []
    },
    "Java": {
        "category": "Programming Languages",
        "aliases": ["java", "core java", "java 8", "java 11"],
        "related": ["Spring", "Spring Boot", "OOP", "Kotlin"],
        "prerequisites": []
    },
    "JavaScript": {
        "category": "Programming Languages",
        "aliases": ["javascript", "js", "vanilla js", "ecmascript", "es6"],
        "related": ["TypeScript", "React", "Node.js", "HTML", "CSS"],
        "prerequisites": []
    },
    
    # Machine Learning & AI
    "Machine Learning": {
        "category": "Machine Learning & AI",
        "aliases": ["machine learning", "ml", "machine-learning", "statistical learning"],
        "related": ["Deep Learning", "NLP", "Computer Vision", "Scikit-Learn", "Python", "Data Analysis"],
        "prerequisites": ["Python"]
    },
    "Deep Learning": {
        "category": "Machine Learning & AI",
        "aliases": ["deep learning", "dl", "neural networks", "ann", "cnn"],
        "related": ["Machine Learning", "TensorFlow", "PyTorch", "Computer Vision", "NLP"],
        "prerequisites": ["Python", "Machine Learning"]
    },
    "NLP": {
        "category": "Machine Learning & AI",
        "aliases": ["nlp", "natural language processing", "text analytics", "computational linguistics"],
        "related": ["Machine Learning", "Deep Learning", "Python", "LLMs"],
        "prerequisites": ["Python", "Machine Learning"]
    },
    "Computer Vision": {
        "category": "Machine Learning & AI",
        "aliases": ["computer vision", "cv", "image processing", "opencv", "object detection"],
        "related": ["Deep Learning", "Machine Learning", "Python", "PyTorch"],
        "prerequisites": ["Python", "Deep Learning"]
    },
    "PyTorch": {
        "category": "Machine Learning & AI",
        "aliases": ["pytorch", "torch"],
        "related": ["Deep Learning", "Machine Learning", "Python"],
        "prerequisites": ["Python", "Deep Learning"]
    },
    "TensorFlow": {
        "category": "Machine Learning & AI",
        "aliases": ["tensorflow", "tf", "keras"],
        "related": ["Deep Learning", "Machine Learning", "Python"],
        "prerequisites": ["Python", "Deep Learning"]
    },

    # Data Science & Analytics
    "Data Analysis": {
        "category": "Data Science & Analytics",
        "aliases": ["data analysis", "data analytics", "data exploring", "exploratory data analysis", "eda"],
        "related": ["Python", "Pandas", "SQL", "Excel", "Data Visualization"],
        "prerequisites": []
    },
    "Pandas": {
        "category": "Data Science & Analytics",
        "aliases": ["pandas", "pd"],
        "related": ["Python", "NumPy", "Data Analysis"],
        "prerequisites": ["Python"]
    },
    "NumPy": {
        "category": "Data Science & Analytics",
        "aliases": ["numpy", "np"],
        "related": ["Python", "Pandas", "SciPy"],
        "prerequisites": ["Python"]
    },
    "Excel": {
        "category": "Data Science & Analytics",
        "aliases": ["excel", "ms excel", "microsoft excel", "spreadsheets"],
        "related": ["Data Analysis", "SQL", "Power BI"],
        "prerequisites": []
    },
    "Data Visualization": {
        "category": "Data Science & Analytics",
        "aliases": ["data visualization", "data visualisation", "dataviz", "matplotlib", "seaborn", "tableau"],
        "related": ["Python", "Pandas", "Data Analysis", "Power BI"],
        "prerequisites": ["Data Analysis"]
    },
    "Power BI": {
        "category": "Data Science & Analytics",
        "aliases": ["power bi", "powerbi", "ms power bi", "power-bi"],
        "related": ["Data Analysis", "Excel", "SQL", "Data Visualization"],
        "prerequisites": ["Excel"]
    },
    "Spark": {
        "category": "Data Science & Analytics",
        "aliases": ["spark", "apache spark", "pyspark"],
        "related": ["Python", "SQL", "Big Data", "Hadoop"],
        "prerequisites": ["Python", "SQL"]
    },

    # Databases & Storage
    "SQL": {
        "category": "Databases & Storage",
        "aliases": ["sql", "structured query language", "relational database", "rdbms"],
        "related": ["PostgreSQL", "MySQL", "Database Design", "Data Analysis"],
        "prerequisites": []
    },
    "PostgreSQL": {
        "category": "Databases & Storage",
        "aliases": ["postgresql", "postgres", "psql"],
        "related": ["SQL", "Database Design"],
        "prerequisites": ["SQL"]
    },
    "Database Design": {
        "category": "Databases & Storage",
        "aliases": ["database design", "db design", "schema design", "data modeling", "er diagrams"],
        "related": ["SQL", "PostgreSQL", "MySQL"],
        "prerequisites": ["SQL"]
    },

    # Web & Frontend
    "HTML": {
        "category": "Web & Frontend",
        "aliases": ["html", "html5"],
        "related": ["CSS", "JavaScript", "Web Development"],
        "prerequisites": []
    },
    "CSS": {
        "category": "Web & Frontend",
        "aliases": ["css", "css3", "styling"],
        "related": ["HTML", "JavaScript", "Tailwind"],
        "prerequisites": []
    },
    "React": {
        "category": "Web & Frontend",
        "aliases": ["react", "react.js", "reactjs", "react js"],
        "related": ["JavaScript", "HTML", "CSS", "Frontend Development"],
        "prerequisites": ["JavaScript", "HTML", "CSS"]
    },
    "TypeScript": {
        "category": "Web & Frontend",
        "aliases": ["typescript", "ts"],
        "related": ["JavaScript", "React", "Node.js"],
        "prerequisites": ["JavaScript"]
    },
    "Node.js": {
        "category": "Web & Frontend",
        "aliases": ["node.js", "nodejs", "node js", "node"],
        "related": ["JavaScript", "Express", "Backend"],
        "prerequisites": ["JavaScript"]
    },
    "FastAPI": {
        "category": "Web & Frontend",
        "aliases": ["fastapi", "fast api", "rest api"],
        "related": ["Python", "Backend", "Docker"],
        "prerequisites": ["Python"]
    },

    # Cloud, DevOps & Systems
    "Linux": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["linux", "unix", "bash", "shell scripting", "ubuntu"],
        "related": ["Docker", "Networking", "DevOps"],
        "prerequisites": []
    },
    "Docker": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["docker", "containerization", "containers"],
        "related": ["Linux", "Kubernetes", "DevOps"],
        "prerequisites": ["Linux"]
    },
    "Kubernetes": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["kubernetes", "k8s"],
        "related": ["Docker", "Linux", "Cloud", "DevOps"],
        "prerequisites": ["Docker", "Linux"]
    },
    "Kafka": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["kafka", "apache kafka", "event streaming", "message queues"],
        "related": ["Java", "Python", "Microservices", "Docker"],
        "prerequisites": ["Java"]
    },
    "AWS": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["aws", "amazon web services", "cloud", "aws cloud"],
        "related": ["Cloud Computing", "Docker", "Linux"],
        "prerequisites": ["Linux"]
    },
    "Cybersecurity": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["cybersecurity", "cyber security", "infosec", "information security", "network security"],
        "related": ["Networking", "Linux"],
        "prerequisites": ["Networking"]
    },
    "Networking": {
        "category": "Cloud, DevOps & Systems",
        "aliases": ["networking", "computer networks", "tcp/ip", "dns"],
        "related": ["Cybersecurity", "Linux"],
        "prerequisites": []
    },
    "Embedded Systems": {
        "category": "Hardware & Systems",
        "aliases": ["embedded systems", "embedded c", "microcontrollers", "arduino"],
        "related": ["C++", "IoT"],
        "prerequisites": ["C++"]
    },
    "IoT": {
        "category": "Hardware & Systems",
        "aliases": ["iot", "internet of things", "smart devices"],
        "related": ["Embedded Systems", "Networking", "Python"],
        "prerequisites": ["Embedded Systems"]
    },
    "ROS": {
        "category": "Hardware & Systems",
        "aliases": ["ros", "robot operating system", "robotics", "ros2"],
        "related": ["C++", "Python", "Linux", "Embedded Systems"],
        "prerequisites": ["C++", "Linux"]
    },

    # Testing & Quality
    "Testing": {
        "category": "Software Engineering & QA",
        "aliases": ["testing", "qa", "software testing", "unit testing", "quality assurance"],
        "related": ["Python", "Java", "CI/CD"],
        "prerequisites": []
    },

    # Design & UX
    "UI Design": {
        "category": "Design & UX",
        "aliases": ["ui design", "user interface design", "ui", "visual design"],
        "related": ["UX Research", "Figma", "HTML", "CSS"],
        "prerequisites": []
    },
    "UX Research": {
        "category": "Design & UX",
        "aliases": ["ux research", "ux", "user experience", "user testing", "wireframing"],
        "related": ["UI Design", "Figma"],
        "prerequisites": []
    },
    "Figma": {
        "category": "Design & UX",
        "aliases": ["figma", "figma design"],
        "related": ["UI Design", "UX Research"],
        "prerequisites": []
    },

    # Soft / Foundational Skills
    "Communication": {
        "category": "Foundational & Soft Skills",
        "aliases": ["communication", "verbal communication", "written communication", "presentation skills"],
        "related": ["Teamwork", "Problem Solving"],
        "prerequisites": []
    }
}

# Inverted index for fast normalization: lowercase alias -> canonical skill name
_ALIAS_LOOKUP: Dict[str, str] = {}
for canonical, data in SKILL_TAXONOMY.items():
    _ALIAS_LOOKUP[canonical.lower()] = canonical
    for alias in data.get("aliases", []):
        _ALIAS_LOOKUP[alias.strip().lower()] = canonical


def normalize_skill(skill: str) -> str:
    """
    Normalizes a single skill string to its canonical name if recognized in taxonomy,
    otherwise cleans and title-cases the string.
    """
    if not skill:
        return ""
    cleaned = skill.strip().lower()
    # Direct alias match
    if cleaned in _ALIAS_LOOKUP:
        return _ALIAS_LOOKUP[cleaned]
    
    # Punctuation/spacing normalization checks (e.g. 'c ++' -> 'c++')
    compact = cleaned.replace(" ", "")
    if compact in _ALIAS_LOOKUP:
        return _ALIAS_LOOKUP[compact]

    # Fallback to cleaned title case
    return skill.strip().title()


def normalize_skills(skills: List[str]) -> List[str]:
    """
    Normalizes a list of skills, deduplicating and preserving canonical ordering.
    """
    seen: Set[str] = set()
    result: List[str] = []
    for s in skills:
        norm = normalize_skill(s)
        if norm and norm.lower() not in seen:
            seen.add(norm.lower())
            result.append(norm)
    return result


def are_skills_equivalent(skill1: str, skill2: str) -> bool:
    """
    Checks if two skill strings refer to the same canonical skill.
    """
    return normalize_skill(skill1).lower() == normalize_skill(skill2).lower()


def get_related_skills(skill: str) -> List[str]:
    """
    Returns related (but non-equivalent) skills from the taxonomy.
    """
    norm = normalize_skill(skill)
    if norm in SKILL_TAXONOMY:
        return SKILL_TAXONOMY[norm].get("related", [])
    return []


def get_prerequisites(skill: str) -> List[str]:
    """
    Returns prerequisite skills required before learning this skill.
    """
    norm = normalize_skill(skill)
    if norm in SKILL_TAXONOMY:
        return SKILL_TAXONOMY[norm].get("prerequisites", [])
    return []


def get_all_standard_skills() -> List[Dict]:
    """
    Returns standard skills metadata for frontend autocompletion, filters, and simulators.
    """
    items = []
    for canonical, info in SKILL_TAXONOMY.items():
        items.append({
            "name": canonical,
            "category": info["category"],
            "aliases": info.get("aliases", []),
            "related": info.get("related", []),
            "prerequisites": info.get("prerequisites", [])
        })
    items.sort(key=lambda x: (x["category"], x["name"]))
    return items
