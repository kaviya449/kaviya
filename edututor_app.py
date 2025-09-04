# EduTutor AI - Simple Python Project

import random

# Small knowledge base
knowledge_base = {
    "python": "Python is a high-level, interpreted programming language that is easy to learn.",
    "loop": "A loop is used to repeat a block of code multiple times.",
    "ai": "Artificial Intelligence is the simulation of human intelligence in machines.",
    "binary": "Binary is a number system that uses only 0 and 1."
}

# Quiz questions
quiz_questions = {
    "python": [
        {"q": "Who developed Python?", "a": "Guido van Rossum"},
        {"q": "Is Python case-sensitive?", "a": "Yes"}
    ],
    "binary": [
        {"q": "What digits are used in the binary system?", "a": "0 and 1"},
        {"q": "Binary 101 is equal to decimal?", "a": "5"}
    ]
}

def explain_topic(topic):
    topic = topic.lower()
    if topic in knowledge_base:
        return knowledge_base[topic]
    else:
        return "Sorry, I don't know about that topic yet."

def quiz(topic):
    topic = topic.lower()
    if topic not in quiz_questions:
        return "I don’t have quiz questions for this topic yet."
    
    questions = quiz_questions[topic]
    score = 0
    
    print("\nLet's start a quick quiz!")
    for q in questions:
        answer = input(q["q"] + " ")
        if answer.strip().lower() == q["a"].lower():
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer is: {q['a']}")
    
    return f"Your score: {score}/{len(questions)}"

# Main program
print("👩‍🏫 Welcome to EduTutor AI!")
name = input("What's your name? ")
print(f"Hello {name}, I'm your learning assistant.")

while True:
    choice = input("\nDo you want an 'explanation', 'quiz', or 'exit'? ").lower()
    
    if choice == "explanation":
        topic = input("Enter the topic you want to learn: ")
        print(explain_topic(topic))
    
    elif choice == "quiz":
        topic = input("Enter topic for quiz (python/binary): ")
        print(quiz(topic))
    
    elif choice == "exit":
        print("Goodbye! Keep learning! 📚")
        break
    else:
        print("Invalid choice. Please type 'explanation',