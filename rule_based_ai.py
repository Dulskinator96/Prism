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


def show_help():
    """Display supported categories and operating instructions."""
    print("\n" + "=" * 64)
    print("                    P R I S M")
    print("             Rule-Based AI System")
    print("=" * 64)
    print("\nPURPOSE")
    print("Classify technical requests and recommend an action.")
    print("\nSUPPORTED KNOWLEDGE DOMAINS")
    print("-" * 64)

    for number, (category, (keywords, action)) in enumerate(
        RULES.items(), start=1
    ):
        print(f"{number:02d} | {category}")
        print(f"     Keywords: {', '.join(keywords)}")

    print("\nHOW TO USE")
    print("Describe a technical request using supported keywords.")
    print("Multiple keywords help determine the best category.")
    print("Equal scores require clarification.")
    print("Unrecognized requests require additional information.")

    print("\nAVAILABLE COMMANDS")
    print("  help     - Display this legend and instructions")
    print("  examples - Display interactive testing examples")
    print("  exit     - End the session")
    print("\nExample: Help me debug Python code.")
    print("=" * 64)


def show_examples():
    """Demonstrate supported categories and fallback behavior."""
    print("\nEXAMPLE REQUESTS AND EXPECTED RESULTS")
    print("-" * 64)

    examples = [
        ("Help me debug Python code.", "Software Development"),
        ("Optimize my MySQL database query.", "Database Systems"),
        ("Improve graphics rendering.", "Graphics and Design"),
        ("My Wi-Fi router has connectivity issues.", "Networking"),
        ("I need to upgrade my GPU and RAM.", "Computer Hardware"),
        ("Explain neural networks.", "Artificial Intelligence"),
        ("Python SQL", "Ambiguous"),
        ("What should I do today?", "Unknown"),
    ]

    for request, expected in examples:
        print(f"Request:  {request}")
        print(f"Expected: {expected}")
        print()

    print("Submit an empty request to test input validation.")
    print("Try these examples or create your own requests.")


def main():
    """Run the interactive Prism interface."""
    show_help()

    while True:
        user_input = input("\nEnter request: ")
        command = user_input.strip().lower()

        if command == "exit":
            print("Prism session ended.")
            break
        elif command == "help":
            show_help()
            continue
        elif command == "examples":
            show_examples()
            continue

        category, recommendation = classify_request(user_input)
        print(f"Category: {category}")
        print(f"Recommendation: {recommendation}")




if __name__ == "__main__":
    main()
