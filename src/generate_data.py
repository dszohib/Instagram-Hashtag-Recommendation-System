import pandas as pd
import random
import os

def generate_instagram_posts(n=1000):
    captions = [
        "Love this view!",
        "Amazing food at the new restaurant",
        "Workout done, feeling great",
        "Travel diaries #wanderlust",
        "My new fashion style",
        "Sunset vibes #relaxing",
        "Throwback to summer #beach",
        "Coffee time #morning",
        "Coding session #developerlife",
        "Weekend fun with friends"
    ]
    
    hashtags = [
        "#love #instagood #photooftheday",
        "#food #yum #delicious",
        "#fitness #health #workout",
        "#travel #wanderlust #adventure",
        "#fashion #style #ootd",
        "#sunset #nature #relaxing",
        "#beach #summer #vacation",
        "#coffee #morning #cafe",
        "#coding #developerlife #python",
        "#weekend #fun #friends"
    ]
    
    data = []
    for i in range(n):
        caption = random.choice(captions)
        tag = hashtags[captions.index(caption)]
        data.append({"caption": caption, "hashtags": tag})
    
    return pd.DataFrame(data)

def main():
    df = generate_instagram_posts(500)
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/posts.csv", index=False)
    print("✅ Dataset generated at data/raw/posts.csv")
    print(df.head())

if __name__ == "__main__":
    main()
