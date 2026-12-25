
"""
Semantic Document Search Engine
A small, dependency-free teaching demo using a curated concept-vector vocabulary.
This is a transparent toy semantic representation, not a production embedding model.
"""

import csv
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "workshops.csv"

# Each concept groups related words.
CONCEPTS = {
    "ai_ml": {
        "ai", "artificial intelligence", "machine learning",
        "neural networks", "predictive models", "models"
    },
    "python_automation": {
        "python", "automation", "automate", "scripts",
        "repetitive tasks", "spreadsheets", "files"
    },
    "cybersecurity": {
        "cybersecurity", "security", "password", "phishing",
        "secure", "threat", "network", "protect accounts",
        "fake messages", "account", "scam", "scams"
    },
    "data_visualization": {
        "data", "dataset", "datasets", "charts",
        "visualization", "visual", "dashboard",
        "storytelling", "analysis"
    },
    "cloud": {
        "cloud", "deploy", "deployment", "hosting",
        "scaling", "monitoring", "infrastructure",
        "application"
    },
    "web_accessibility": {
        "website", "websites", "accessible", "accessibility",
        "inclusive", "keyboard", "interface", "readable"
    },
    "robotics": {
        "robot", "robotics", "sensors", "sensor",
        "microcontroller", "movement"
    },
    "career": {
        "resume", "interview", "career", "job",
        "projects", "technical interview"
    }
}


def normalize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def load_workshops():
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lexical_score(query, document):
    q = set(normalize(query))
    d = set(normalize(document))
    return len(q & d) / max(len(q), 1)


def semantic_vector(text):
    """Create a simple 8-D concept vector."""
    lowered = text.lower()
    tokens = set(normalize(text))
    vector = []

    for terms in CONCEPTS.values():
        hit = (
            any(term in lowered for term in terms if " " in term)
            or bool(tokens.intersection(terms))
        )
        vector.append(1.0 if hit else 0.0)

    return vector


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))

    return dot / (na * nb) if na and nb else 0.0


def search(query, mode="semantic", limit=3):
    rows = load_workshops()
    results = []

    for row in rows:
        content = (
            row["title"] + " " +
            row["category"] + " " +
            row["description"]
        )

        if mode == "lexical":
            score = lexical_score(query, content)
        else:
            score = cosine(
                semantic_vector(query),
                semantic_vector(content)
            )

        results.append({
            "id": row["id"],
            "title": row["title"],
            "category": row["category"],
            "date": row["date"],
            "score": round(score, 4)
        })

    return sorted(
        results,
        key=lambda item: (-item["score"], item["id"])
    )[:limit]


def main():
    print("Semantic Document Search Engine")
    print("Available fields: title, category, date, description")

    query = input("Enter your search: ").strip()

    if not query:
        print("Please enter a non-empty query.")
        return

    results = search(query)

    # Display only results with a score of 0.50 or higher
    confident_results = [
        item for item in results
        if item["score"] >= 0.50
    ]

    if not confident_results:
        print(
            "No confident match found. "
            "Please try another search."
        )
        return

    print("\nTop results:")

    for item in confident_results:
        print(
            f'{item["score"]:.4f} | '
            f'{item["title"]} ({item["category"]}) | '
            f'{item["date"]}'
        )


if __name__ == "__main__":
    main()
