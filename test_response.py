from response_engine import generate_response
questions = [
    "Hello",
    "Tell me about AI Engineer",
    "What skills do I need to become an AI Engineer?",
    "What is the salary of a Data Scientist?",
    "What education is required for Software Engineer?",
    "What is the future of Cybersecurity Analyst?",
    "How do I start my career as a Full Stack Developer?",
    "List careers"
]
for question in questions:
    print("\n👤 User:", question)
    response = generate_response(question)
    print("🤖 Counselor:", response)
    print("-" * 60)