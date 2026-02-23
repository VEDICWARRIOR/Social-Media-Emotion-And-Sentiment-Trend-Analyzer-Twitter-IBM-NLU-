import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import ast

st.set_page_config(page_title="Twitter Trend Analyzer", layout="wide")

st.title("Twitter Emotion & Sentiment Trend Analyzer")
st.write("Real-time Sentiment, Emotion & Keyword Insights")

# ----------------------------
# Load CSV
# ----------------------------
uploaded_file = st.sidebar.file_uploader(
    "Upload tweets_nlu_analysis.csv",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("tweets_nlu_analysis.csv")
    except:
        st.warning("Upload a CSV file or generate one first.")
        st.stop()

if df.empty:
    st.error("CSV file is empty.")
    st.stop()

# ----------------------------
# Sentiment Distribution
# ----------------------------
st.subheader("Sentiment Distribution")

sentiment_count = df["sentiment"].value_counts()

fig1, ax1 = plt.subplots()
ax1.bar(sentiment_count.index, sentiment_count.values)
ax1.set_xlabel("Sentiment")
ax1.set_ylabel("Count")
st.pyplot(fig1)

# ----------------------------
# Emotion Scores
# ----------------------------
st.subheader("Average Emotion Scores")

df["emotions"] = df["emotions"].apply(
    lambda x: ast.literal_eval(x) if isinstance(x, str) else x
)

emotion_df = pd.DataFrame(list(df["emotions"]))
emotion_avg = emotion_df.mean()

fig2, ax2 = plt.subplots()
ax2.bar(emotion_avg.index, emotion_avg.values)
ax2.set_xlabel("Emotion")
ax2.set_ylabel("Average Score")
st.pyplot(fig2)

# ----------------------------
# Top Keywords
# ----------------------------
st.subheader("Top Keywords")

df["keywords"] = df["keywords"].apply(
    lambda x: ast.literal_eval(x) if isinstance(x, str) else x
)

all_keywords = sum(df["keywords"], [])
top_keywords = pd.Series(all_keywords).value_counts().head(15)

fig3, ax3 = plt.subplots()
ax3.bar(top_keywords.index, top_keywords.values)
ax3.set_xticklabels(top_keywords.index, rotation=45, ha="right")
ax3.set_xlabel("Keyword")
ax3.set_ylabel("Frequency")
st.pyplot(fig3)

st.success("Dashboard generated successfully.")