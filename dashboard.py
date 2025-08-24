import streamlit as st
import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

# Title
st.title("📊 Sentiment Analysis Dashboard")

# User input
user_text = st.text_area("Enter text for sentiment analysis:")

if st.button("Analyze"):
    if user_text.strip():
        # Perform sentiment analysis
        blob = TextBlob(user_text)
        sentiment_score = blob.sentiment.polarity

        # Show result
        if sentiment_score > 0:
            st.success(f"Positive 😊 (Score: {sentiment_score:.2f})")
        elif sentiment_score < 0:
            st.error(f"Negative 😡 (Score: {sentiment_score:.2f})")
        else:
            st.info(f"Neutral 😐 (Score: {sentiment_score:.2f})")

        # Visualization
        fig, ax = plt.subplots()
        ax.bar(["Sentiment Score"], [sentiment_score], color="skyblue")
        ax.set_ylim(-1, 1)
        st.pyplot(fig)
    else:
        st.warning("⚠️ Please enter some text first.")
