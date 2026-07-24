from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def analyze_sentiment(text):

    textblob_score = TextBlob(text).sentiment.polarity

    vader_score = analyzer.polarity_scores(text)["compound"]

    final_score = (textblob_score + vader_score) / 2

    if final_score > 0.1:
        return "Positive 😊"

    elif final_score < -0.1:
        return "Negative 😞"

    else:
        return "Neutral 😐"