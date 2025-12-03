"""
train.py
Train the spam classifier and save model + vectorizer to ./models/
This script downloads the SMS Spam Collection from GitHub and trains
a MultinomialNB model. Requires internet access.
Usage:
    python train.py
Outputs:
    ./models/spam_model.joblib
    ./models/vectorizer.joblib
"""
import os
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib

DATA_URL = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
os.makedirs("models", exist_ok=True)

def load_data(url=DATA_URL):
    df = pd.read_csv(url, sep="\t", header=None, names=["label", "message"])
    df = df.dropna(subset=["message"])
    df['label_num'] = df['label'].map({'ham':0, 'spam':1})
    return df

def preprocess_and_train(df):
    X = df['message'].astype(str)
    y = df['label_num']
    # minimal preprocessing: lowercasing and remove English stopwords via CountVectorizer
    vectorizer = CountVectorizer(lowercase=True, stop_words='english', ngram_range=(1,1))
    X_vec = vectorizer.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2, random_state=42, stratify=y)
    model = MultinomialNB(alpha=1.0)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print("Test accuracy:", acc)
    print("Classification report:")
    print(classification_report(y_test, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))
    # Save artifacts
    joblib.dump(model, os.path.join("models", "spam_model.joblib"))
    joblib.dump(vectorizer, os.path.join("models", "vectorizer.joblib"))
    print("Saved model and vectorizer to ./models/")
    return model, vectorizer

if __name__ == "__main__":
    df = load_data()
    preprocess_and_train(df)
