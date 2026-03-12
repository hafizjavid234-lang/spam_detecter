import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
data = pd.read_csv("spam_dataset.csv")

# Features and labels
X = data["message"].astype(str)
y = data["label"].astype(str)

# Convert text into numbers
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Prediction function
def predict_spam(message):
    message = str(message)
    msg_vector = vectorizer.transform([message])
    prediction = model.predict(msg_vector)
    return prediction[0]