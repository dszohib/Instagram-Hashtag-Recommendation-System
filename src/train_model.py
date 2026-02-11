import joblib
from sklearn.neighbors import NearestNeighbors
from preprocess import preprocess
import os

MODEL_PATH = "outputs/model/hashtag_model.pkl"

def train_model():
    X, y, vectorizer = preprocess()

    # Using Nearest Neighbors to recommend hashtags
    model = NearestNeighbors(n_neighbors=3, algorithm='ball_tree')
    model.fit(X)

    # Save model and vectorizer together
    os.makedirs("outputs/model", exist_ok=True)
    joblib.dump({"model": model, "vectorizer": vectorizer, "hashtags": y.tolist()}, MODEL_PATH)
    print(f"✅ Model saved at {MODEL_PATH}")

if __name__ == "__main__":
    train_model()
