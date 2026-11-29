from nlp_engine import detect_intent
from career_extractor import extract_career

questions = [
    "What skills do I need to become an AI Engineer?",
    "What is the salary of a Data Scientist?",
    "How can I become a Software Engineer?"
]

for question in questions:

    intent = detect_intent(question)
    career = extract_career(question)

    print("User:", question)
    print("Intent:", intent)
    print("Career:", career)
    print("=" * 50)
    