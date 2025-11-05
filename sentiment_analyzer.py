from textblob import TextBlob

def analyze_sentiment(sentence):
    """
    Analyzes the sentiment of a sentence and returns a string
    with a corresponding emoji.
    """
    analysis = TextBlob(sentence)
    polarity = analysis.sentiment.polarity

    if polarity > 0.5:
        return "super happy! 😄"
    elif polarity > 0.1:
        return "positive. 😊"
    elif polarity < -0.5:
        return "pretty angry. 😠"
    elif polarity < -0.1:
        return "a bit sad. 😢"
    else:
        return "neutral. 😐"

if __name__ == "__main__":
    while True:
        user_input = input("Enter a sentence to analyze (or 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break
        
        sentiment = analyze_sentiment(user_input)
        print(f"\n✨ Here's the sentiment analysis: ✨\n\n{sentiment}\n")
