import joblib

MODEL_PATH = "outputs/model/hashtag_model.pkl"

def recommend_hashtags(caption):
    data = joblib.load(MODEL_PATH)
    model = data["model"]
    vectorizer = data["vectorizer"]
    hashtags = data["hashtags"]

    X_input = vectorizer.transform([caption])
    distances, indices = model.kneighbors(X_input)
    
    recommended_tags = [hashtags[idx] for idx in indices[0]]
    return recommended_tags

if __name__ == "__main__":
    caption = "Enjoying the beautiful sunset"
    print("Recommended Hashtags:", recommend_hashtags(caption))
