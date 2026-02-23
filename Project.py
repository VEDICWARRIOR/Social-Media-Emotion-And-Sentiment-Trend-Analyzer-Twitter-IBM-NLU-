import os
import re
import time
import tweepy
import pandas as pd
from dotenv import load_dotenv
from ibm_watson import NaturalLanguageUnderstandingV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson.natural_language_understanding_v1 import (
    Features, SentimentOptions, EmotionOptions, KeywordsOptions
)

# ----------------------------
# Load Environment Variables
# ----------------------------
load_dotenv()

TWITTER_BEARER = os.getenv("TWITTER_BEARER_TOKEN")
IBM_KEY = os.getenv("IBM_NLU_API_KEY")
IBM_URL = os.getenv("IBM_NLU_URL")

if not TWITTER_BEARER or not IBM_KEY or not IBM_URL:
    raise ValueError("Missing environment variables. Check your .env file.")

# ----------------------------
# Authenticate APIs
# ----------------------------
client = tweepy.Client(bearer_token=TWITTER_BEARER)

authenticator = IAMAuthenticator(IBM_KEY)
nlu = NaturalLanguageUnderstandingV1(
    version="2022-04-07",
    authenticator=authenticator
)
nlu.set_service_url(IBM_URL)


# ----------------------------
# Fetch Tweets
# ----------------------------
def fetch_tweets(keyword, limit=30):
    try:
        response = client.search_recent_tweets(
            query=f"{keyword} -is:retweet lang:en",
            max_results=limit,
            tweet_fields=["created_at", "text", "author_id"]
        )

        if not response.data:
            print("No tweets found.")
            return pd.DataFrame()

        tweets = []
        for t in response.data:
            tweets.append({
                "timestamp": t.created_at,
                "user": t.author_id,
                "text": t.text
            })

        return pd.DataFrame(tweets)

    except Exception as e:
        print(f"Error fetching tweets: {e}")
        return pd.DataFrame()


# ----------------------------
# Clean Text
# ----------------------------
def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = text.replace("\n", " ")
    return text.strip()


# ----------------------------
# Analyze with IBM Watson
# ----------------------------
def analyze(text):
    if not text.strip():
        return "neutral", {}, []

    try:
        response = nlu.analyze(
            text=text,
            features=Features(
                sentiment=SentimentOptions(),
                emotion=EmotionOptions(),
                keywords=KeywordsOptions(limit=5)
            )
        ).get_result()

        sentiment = response["sentiment"]["document"]["label"]
        emotions = response["emotion"]["document"]["emotion"]
        keywords = [k["text"] for k in response.get("keywords", [])]

        return sentiment, emotions, keywords

    except Exception as e:
        print(f"NLU Error: {e}")
        return "error", {}, []


# ----------------------------
# Main Execution
# ----------------------------
def main():
    keyword = input("Enter keyword to analyze: ")
    limit = int(input("Number of tweets (max 100): ") or 30)

    print("\nFetching tweets...")
    tweets_df = fetch_tweets(keyword, limit)

    if tweets_df.empty:
        print("No data to process.")
        return

    tweets_df["clean_text"] = tweets_df["text"].apply(clean_text)

    sentiments = []
    emotions_list = []
    keywords_list = []

    print("Analyzing tweets...")
    for text in tweets_df["clean_text"]:
        s, e, k = analyze(text)
        sentiments.append(s)
        emotions_list.append(e)
        keywords_list.append(k)
        time.sleep(0.5)  # Prevent aggressive API calls

    tweets_df["sentiment"] = sentiments
    tweets_df["emotions"] = emotions_list
    tweets_df["keywords"] = keywords_list

    tweets_df.to_csv("tweets_nlu_analysis.csv", index=False)

    print("\nSaved: tweets_nlu_analysis.csv")
    print("\n=== SENTIMENT TREND ===")
    print(tweets_df["sentiment"].value_counts())

    print("\n=== TOP EMOTIONS (Average) ===")
    emotion_df = pd.DataFrame(list(tweets_df["emotions"]))
    print(emotion_df.mean())

    print("\n=== TOP KEYWORDS ===")
    all_keywords = sum(tweets_df["keywords"], [])
    print(pd.Series(all_keywords).value_counts().head(10))


if __name__ == "__main__":
    main()