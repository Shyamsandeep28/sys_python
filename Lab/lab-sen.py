from transformers import pipeline

# Create the sentiment analysis pipeline
sentiment_analyzer = pipeline("sentiment-analysis")


# Take input from the user
text = input("Enter a sentence or review: ")


# Perform sentiment analysis
result = sentiment_analyzer(text)


# Extract sentiment and confidence score
sentiment = result[0]["label"]
confidence = result[0]["score"]


# Display the result
print("\n----- Sentiment Analysis Result -----")
print("Input Text :", text)
print("Sentiment  :", sentiment)
print("Confidence :", round(confidence, 2))