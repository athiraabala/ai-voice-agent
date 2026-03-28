import re

# ---------------- INTRO FLOW ----------------
intro = [
    "Hi, am I speaking with the patient?",
    "This is a medication check-in call.",
    "Do you have a minute to answer a few quick questions?"
]

# ---------------- QUESTIONS ----------------
questions = [
    "What is your current weight?",
    "Are you experiencing any side effects?",
    "Are you taking your medication regularly?",
    "Do you have any allergies?",
    "Have you missed any doses recently?",
    "Are you feeling better compared to last week?",
    "Any new symptoms?",
    "Do you need a refill?",
    "Any doctor consultation needed?",
    "Are you following diet restrictions?",
    "Are you experiencing dizziness?",
    "Do you have nausea?",
    "Any pain currently?",
    "Would you like to schedule an appointment?"
]

# ---------------- WORD → NUMBER ----------------
word_to_number = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10
}

def extract_number(text):
    # direct number (e.g., 62.5)
    match = re.search(r"\d+(\.\d+)?", text)
    if match:
        return match.group()

    # word-based (e.g., sixty two point five)
    text = text.lower()
    words = text.split()

    numbers = []
    for w in words:
        if w in word_to_number:
            numbers.append(str(word_to_number[w]))
        elif w == "point":
            numbers.append(".")

    if numbers:
        return "".join(numbers)

    return None


# ---------------- MAIN AGENT LOGIC ----------------
def process_input(user_input, question):

    text = user_input.lower()

    # ---------------- EDGE CASES ----------------

    if "not interested" in text or "stop" in text:
        return {
            "answer": "opted_out",
            "response": "No problem at all. I’ll stop here. Have a great day!"
        }

    if "call later" in text or "busy" in text:
        return {
            "answer": "reschedule",
            "response": "Sure, I can arrange for a callback at a more convenient time."
        }

    if "wrong number" in text:
        return {
            "answer": "wrong_number",
            "response": "Apologies for the inconvenience. I’ll update our records right away."
        }

    if "price" in text or "cost" in text:
        return {
            "answer": None,
            "response": "That’s a good question. Pricing depends on your provider. Let’s complete this check-in first, and I can guide you afterward."
        }

    if any(word in text for word in ["severe", "emergency", "serious", "chest pain"]):
        return {
            "answer": "escalate",
            "response": "That sounds concerning. I strongly recommend contacting your doctor immediately. I’ll flag this for urgent follow-up."
        }

    # ---------------- QUESTION-SPECIFIC LOGIC ----------------

    if "weight" in question.lower():
        number = extract_number(user_input)

        if not number:
            return {
                "answer": None,
                "response": "Sorry, I didn’t catch the number clearly. Could you please repeat your weight?"
            }

        return {
            "answer": number,
            "response": f"Got it, your current weight is {number} kilograms."
        }

    if "side effects" in question.lower():
        return {
            "answer": user_input,
            "response": "Thanks for sharing that. I’ve noted your side effects."
        }

    if "medication" in question.lower():
        return {
            "answer": user_input,
            "response": "That’s helpful to know. Staying consistent with medication is really important."
        }

    if "allergies" in question.lower():
        return {
            "answer": user_input,
            "response": "Alright, I’ve recorded your allergies."
        }

    if "missed any doses" in question.lower():
        return {
            "answer": user_input,
            "response": "Thanks for letting me know. I’ve noted your response."
        }

    if "feeling better" in question.lower():
        return {
            "answer": user_input,
            "response": "Good to hear. I’ve recorded how you're feeling."
        }

    if "new symptoms" in question.lower():
        return {
            "answer": user_input,
            "response": "Thanks for sharing that. I’ve noted the new symptoms."
        }

    if "refill" in question.lower():
        return {
            "answer": user_input,
            "response": "Got it. I’ll note your refill requirement."
        }

    if "consultation" in question.lower():
        return {
            "answer": user_input,
            "response": "Understood. I’ll mark that for follow-up if needed."
        }

    if "diet" in question.lower():
        return {
            "answer": user_input,
            "response": "Great, I’ve noted your dietary habits."
        }

    if "dizziness" in question.lower():
        return {
            "answer": user_input,
            "response": "Thanks for sharing that. I’ve recorded it."
        }

    if "nausea" in question.lower():
        return {
            "answer": user_input,
            "response": "Alright, I’ve noted your response."
        }

    if "pain" in question.lower():
        return {
            "answer": user_input,
            "response": "I understand. I’ve recorded your condition."
        }

    if "appointment" in question.lower():
        return {
            "answer": user_input,
            "response": "Perfect, I’ll note your preference regarding scheduling."
        }

    # ---------------- DEFAULT ----------------

    return {
        "answer": user_input,
        "response": "Got it, thanks for sharing that."
    }