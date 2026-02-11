import streamlit as st
from recommend import recommend_hashtags

st.title("📸 Instagram Hashtag Recommender")
st.write("Enter your post caption and get recommended hashtags!")

caption = st.text_input("Your Caption:")

if st.button("Get Hashtags"):
    if caption:
        tags = recommend_hashtags(caption)
        st.success("Recommended Hashtags:")
        for t in tags:
            st.write(t)
    else:
        st.error("Please enter a caption!")
