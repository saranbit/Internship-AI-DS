from career_extractor import extract_career

questions = [
    "Tell me about AI Engineer",
    "What salary does a Data Scientist earn?",
    "How can I become a Software Engineer?",
    "What skills are required for Cybersecurity Analyst?",
    "I want to become a Web Developer"
]

for question in questions:

    career = extract_career(question)

    print("Question:", question)
    print("Career:", career)
    print("-" * 40)