def get_suggestion(emotion):

    suggestions = {

        "Happy 😊":
        "Keep doing what makes you happy and productive.",

        "Sad 😢":
        "Take a short walk, talk to a friend, or listen to relaxing music.",

        "Angry 😡":
        "Try deep breathing exercises and take a break.",

        "Fear 😨":
        "Focus on what you can control and take one step at a time."
    }

    return suggestions.get(
        emotion,
        "Have a good day!"
    )