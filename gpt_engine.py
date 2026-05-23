import re
from difflib import SequenceMatcher

# ==========================================
# TEXT SIMILARITY
# ==========================================

def similarity(a, b):

    return SequenceMatcher(
        None,
        a.lower(),
        b.lower()
    ).ratio()

# ==========================================
# LOCAL AI EVALUATION
# ==========================================

def gpt_evaluate(question, answer, subject):

    q_words = set(
        question.lower().split()
    )

    a_words = set(
        answer.lower().split()
    )

    matched = q_words.intersection(
        a_words
    )

    keyword_score = len(matched)

    sim = similarity(
        question,
        answer
    )

    final_score = round(
        min(10, (sim * 10) + (keyword_score / 8))
    )

    mistakes = []

    if len(answer.split()) < 20:
        mistakes.append(
            "Answer is too short"
        )

    if keyword_score < 5:
        mistakes.append(
            "Important keywords missing"
        )

    if sim < 0.3:
        mistakes.append(
            "Answer relevance is low"
        )

    feedback = []

    if final_score >= 8:
        feedback.append(
            "Excellent understanding"
        )

    elif final_score >= 5:
        feedback.append(
            "Good effort but needs improvement"
        )

    else:
        feedback.append(
            "Weak answer structure"
        )

    result = f"""
Score: {final_score}/10

Keyword Match: {keyword_score}

Mistakes:
- {' | '.join(mistakes)}

Feedback:
- {' | '.join(feedback)}

Final Remark:
- AI evaluation completed successfully
"""

    return result

# ==========================================
# EXTRACT SCORE
# ==========================================

def extract_score(text):

    match = re.search(
        r'(\d+)/10',
        text
    )

    if match:
        return int(match.group(1))

    return 0