def generate_response(text, lang):
    text = text.lower()

    if "time" in text:
        return "The current time is not available right now"

    if lang == "te":
        return "నేను మీ వాయిస్ అసిస్టెంట్‌ని"

    return "I am your assistant"
