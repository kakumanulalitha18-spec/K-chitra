def detect_emotion(text):

    text = text.lower()

    happy_words = [
        "happy",
        "joy",
        "great",
        "awesome",
        "love",
        "excited",
        "wonderful"
    ]

    sad_words = [
        "sad",
        "cry",
        "depressed",
        "upset",
        "hurt",
        "lonely"
    ]

    angry_words = [
        "angry",
        "hate",
        "mad",
        "annoyed",
        "frustrated"
    ]

    fear_words = [
        "fear",
        "afraid",
        "scared",
        "worried",
        "nervous"
    ]

    if any(word in text for word in happy_words):
        return "Happy 😊"

    elif any(word in text for word in sad_words):
        return "Sad 😢"

    elif any(word in text for word in angry_words):
        return "Angry 😡"

    elif any(word in text for word in fear_words):
        return "Fear 😨"

    return "Neutral 😐"