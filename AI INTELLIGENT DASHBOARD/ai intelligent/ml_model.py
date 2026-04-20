import random

def predict_threat(input_data):
    """
    Simulated AI model (can be replaced with real ML model)
    """

    threat_keywords = ["attack", "malware", "virus", "hack", "phishing"]

    score = 0

    for word in threat_keywords:
        if word in input_data.lower():
            score += 1

    if score >= 2:
        return "High", random.randint(80, 95)
    elif score == 1:
        return "Medium", random.randint(50, 79)
    else:
        return "Low", random.randint(10, 49)
