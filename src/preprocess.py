import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

DATA_PATH = "data/raw/posts.csv"

def preprocess():
    df = pd.read_csv(DATA_PATH)
    captions = df["caption"]
    hashtags = df["hashtags"]

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(captions)

    return X, hashtags, vectorizer

if __name__ == "__main__":
    X, y, vec = preprocess()
    print("✅ Preprocessing done")
    print("Sample vectorized caption shape:", X.shape)
