"""Prism: A rule-based task classification system."""

import re


# Predefined categories, keywords, and recommended actions.
RULES = {
    "Software Development": (
        ["python", "programming", "debugging", "function", "code"],
        "Review the code and identify implementation issues."
    ),
    "Database Systems": (
        ["sql", "database", "query", "table", "mysql"],
        "Review the database structure and query logic."
    ),
    "Graphics and Design": (
        ["graphics", "rendering", "texture", "animation"],
        "Review visual requirements and rendering settings."
    ),
    "Networking": (
        ["network", "wifi", "wi-fi", "router", "connectivity"],
        "Check network configuration and connectivity."
    ),
    "Computer Hardware": (
        ["hardware", "gpu", "ram", "processor", "cpu"],
        "Inspect hardware specifications and performance."
    ),
    "Artificial Intelligence": (
        ["ai", "neural network", "llm", "machine learning"],
        "Identify the appropriate AI technique."
    )
}


def classify_request(user_input):
    """Classify a request using predefined keyword rules."""

    # Normalize input for case-insensitive matching.
    text = user_input.lower().strip()

    # Rule 9: Reject empty input.
    if not text:
        return "Invalid Input", "Please enter a request."

    # Normalize known plural variations into canonical keywords.
    aliases = {
        "databases": "database",
        "queries": "query",
        "tables": "table",
        "functions": "function",
        "textures": "texture",
        "animations": "animation",
        "networks": "network",
        "routers": "router",
        "processors": "processor",
        "gpus": "gpu",
        "cpus": "cpu",
        "neural networks": "neural network",
        "llms": "llm"
    }

    for alias in sorted(aliases, key=len, reverse=True):
        text = re.sub(
            r"\b" + re.escape(alias) + r"\b",
            aliases[alias],
            text
        )

    # Rules 1-6: Evaluate predefined keywords and phrases.
    scores = {category: 0 for category in RULES}

    keyword_rules = [
        (word, category)
        for category, (keywords, action) in RULES.items()
        for word in keywords
    ]

    # Evaluate longer phrases first. Remove matched text so that
    # overlapping words cannot trigger unrelated categories.
    remaining = text

    for word, category in sorted(
        keyword_rules, key=lambda item: len(item[0]), reverse=True
    ):
        pattern = r"\b" + re.escape(word) + r"\b"

        if re.search(pattern, remaining):
            scores[category] += 1
            remaining = re.sub(
                pattern,
                lambda match: " " * len(match.group()),
                remaining
            )

    highest_score = max(scores.values())

    # Identify categories sharing the highest score.
    matches = [
        category for category, score in scores.items()
        if score == highest_score
    ]

    # Rules 7-8: Handle unknown and ambiguous requests.
    if highest_score == 0:
        return "Unknown", "Please provide additional information."

    elif len(matches) > 1:
        return "Ambiguous", "Please clarify: " + ", ".join(matches)

    # Return the category and its predefined recommendation.
    else:
        category = matches[0]
        return category, RULES[category][1]


def main():
    """Receive user input and display rule-based recommendations."""

    print("=== PRISM: Rule-Based AI System ===")
    print("Describe your request or type 'exit' to quit.")

    while True:
        user_input = input("\nEnter request: ")

        # Rule 10: Terminate when the user enters exit.
        if user_input.strip().lower() == "exit":
            print("Prism session ended.")
            break

        category, recommendation = classify_request(user_input)

        print(f"Category: {category}")
        print(f"Recommendation: {recommendation}")


if __name__ == "__main__":
    main()
