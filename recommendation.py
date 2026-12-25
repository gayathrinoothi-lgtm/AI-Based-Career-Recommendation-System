
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CAREERS = {
    "Software Developer": {
        "skills": ["python", "java", "c++", "programming", "problem solving", "sql"],
        "interests": ["coding", "software", "application development"],
        "education": "B.Tech / BCA / MCA",
        "description": "Develops software applications and systems.",
        "learning": ["Python", "Data Structures", "SQL", "Git", "Web Development"]
    },
    "Data Scientist": {
        "skills": ["python", "machine learning", "statistics", "pandas", "numpy", "sql"],
        "interests": ["data analysis", "mathematics", "research"],
        "education": "B.Tech / B.Sc / MCA",
        "description": "Analyzes data and builds predictive models.",
        "learning": ["Python", "Statistics", "Pandas", "Machine Learning"]
    },
    "AI Engineer": {
        "skills": ["python", "deep learning", "machine learning", "nlp", "tensorflow"],
        "interests": ["artificial intelligence", "automation", "robotics"],
        "education": "B.Tech / MCA / M.Tech",
        "description": "Develops intelligent AI-powered applications.",
        "learning": ["Python", "Deep Learning", "NLP", "Neural Networks"]
    },
    "Web Developer": {
        "skills": ["html", "css", "javascript", "python", "react", "sql"],
        "interests": ["web design", "website development", "frontend"],
        "education": "B.Tech / BCA / MCA",
        "description": "Creates and maintains websites.",
        "learning": ["HTML", "CSS", "JavaScript", "React", "Backend"]
    },
    "Cybersecurity Analyst": {
        "skills": ["networking", "linux", "python", "security", "ethical hacking"],
        "interests": ["cybersecurity", "network security", "privacy"],
        "education": "B.Tech / BCA / MCA",
        "description": "Protects computer systems and networks.",
        "learning": ["Networking", "Linux", "Security Fundamentals", "Python"]
    },
    "Cloud Engineer": {
        "skills": ["python", "linux", "networking", "aws", "azure", "docker"],
        "interests": ["cloud computing", "servers", "infrastructure"],
        "education": "B.Tech / MCA",
        "description": "Designs and manages cloud infrastructure.",
        "learning": ["Linux", "AWS", "Azure", "Docker", "Networking"]
    },
    "UI/UX Designer": {
        "skills": ["design", "figma", "creativity", "prototyping", "wireframing"],
        "interests": ["design", "creativity", "user experience"],
        "education": "Any Degree",
        "description": "Designs user-friendly digital experiences.",
        "learning": ["Figma", "UI Design", "UX Research", "Prototyping"]
    },
    "Business Analyst": {
        "skills": ["excel", "sql", "communication", "statistics", "power bi"],
        "interests": ["business", "analytics", "problem solving"],
        "education": "BBA / B.Com / B.Tech / MBA",
        "description": "Uses data to improve business decisions.",
        "learning": ["Excel", "SQL", "Power BI", "Business Analysis"]
    }
}


def recommend_careers(skills, interests, education):
    student_profile = " ".join(skills + interests)

    career_names = list(CAREERS.keys())

    career_documents = [
        " ".join(
            details["skills"] + details["interests"]
        )
        for details in CAREERS.values()
    ]

    documents = [student_profile] + career_documents

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        matrix[0:1],
        matrix[1:]
    )[0]

    results = []

    for i, career in enumerate(career_names):
        details = CAREERS[career]

        score = float(similarities[i]) * 100

        matched = [
            skill for skill in details["skills"]
            if skill.lower() in [s.lower() for s in skills]
        ]

        missing = [
            skill for skill in details["skills"]
            if skill.lower() not in [s.lower() for s in skills]
        ]

        results.append({
            "career": career,
            "score": round(score, 2),
            "description": details["description"],
            "education": details["education"],
            "matched_skills": matched,
            "missing_skills": missing,
            "learning": details["learning"]
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results[:3]
