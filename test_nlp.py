from nlp_engine import detect_intent

questions = [
    "Hello",
    "What is the salary of an AI Engineer?",
    "What skills should I learn?",
    "Which degree is required?",
    "Is this career in demand?",
    "How to start my career?",
    "Show me career options",
    "Tell me about software engineering",
    "I want some help"
]

for question in questions:

    intent = detect_intent(question)

    print("Question:", question)
    print("Intent:", intent)
    print("-" * 40)