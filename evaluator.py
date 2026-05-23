import re

def evaluate_answer(question, answer, subject):
    question = question.lower()
    answer = answer.lower()

    score = 0
    max_score = 10

    # -------------------------------
    # 1. Keyword extraction from question
    # -------------------------------
    keywords = re.findall(r'\w+', question)

    matches = sum(1 for k in keywords if k in answer)
    keyword_score = min(5, matches)
    score += keyword_score

    # -------------------------------
    # 2. Length scoring
    # -------------------------------
    words = len(answer.split())
    if words > 120:
        score += 3
    elif words > 60:
        score += 2
    else:
        score += 1

    # -------------------------------
    # 3. Subject-based intelligence
    # -------------------------------
    if subject == "Maths":
        if any(sym in answer for sym in ["=", "+", "-", "*", "/"]):
            score += 1

    if subject == "Science":
        if any(word in answer for word in ["because", "therefore", "reaction", "energy"]):
            score += 1

    if subject == "English":
        if "." in answer:
            score += 1

    return min(score, max_score), keyword_score, words