from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(text: str):
    """
    Returns (label, score) for a given text.
    """
    if not text:
        return "Neutral", 0.0

    score = analyzer.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "Positive", round(score * 100, 1)
    elif score <= -0.05:
        return "Negative", round(abs(score) * 100, 1)
    else:
        return "Neutral", round(abs(score) * 100, 1)
