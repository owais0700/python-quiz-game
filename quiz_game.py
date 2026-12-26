"""A small multiple-choice quiz game with score and feedback.

Each question is stored as a tuple:
(question text, list of options, index of the correct option)
The correct index starts from 0, so 0 means the first option.
"""

QUESTIONS = [
    ("What does CPU stand for?",
     ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility"], 0),
    ("Which keyword defines a function in Python?",
     ["func", "def", "function"], 1),
    ("What is 15% of 200?",
     ["20", "25", "30"], 2),
    ("Which data structure uses FIFO order?",
     ["Stack", "Queue", "Tree"], 1),
    ("What is the chemical symbol for gold?",
     ["Ag", "Fe", "Au"], 2),
]


def ask_answer():
    """Keep asking until the user types 1, 2 or 3."""
    while True:
        choice = input("Your answer (1-3): ").strip()
        if choice in ("1", "2", "3"):
            return int(choice) - 1  # convert to 0-based index
        print("Please type 1, 2 or 3.")


def run(answers=None):
    """Run the quiz. Pass a list of answers for a quick demo test."""
    score = 0

    for number, (question, options, correct) in enumerate(QUESTIONS, start=1):
        print(f"\nQ{number}. {question}")
        for option_number, option in enumerate(options, start=1):
            print(f"  {option_number}. {option}")

        answer = answers[number - 1] if answers else ask_answer()

        if answer == correct:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {options[correct]}")

    print(f"\nFinal score: {score}/{len(QUESTIONS)}")
    return score


if __name__ == "__main__":
    import sys

    # Demo mode answers every question correctly, so we can test quickly.
    run([0, 1, 2, 1, 2] if "--demo" in sys.argv else None)
