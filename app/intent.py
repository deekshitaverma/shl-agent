def detect_intent(message: str):

    message = message.lower()

    if "compare" in message:
        return "compare"

    if "actually" in message or "instead" in message or "also" in message:
        return "refine"

    if len(message.split()) < 4:
        return "clarify"

    return "recommend"