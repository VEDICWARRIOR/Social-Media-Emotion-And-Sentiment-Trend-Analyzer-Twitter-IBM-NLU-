## Twitter Emotion & Sentiment Trend Analyzer ##

This project fetches real-time tweets, processes them with IBM Watson Natural Language Understanding, stores the analysis in a CSV file, and visualizes results using a Streamlit dashboard. The system gives a full pipeline from data collection to insight generation.

______________________________________

## Features ##

- Fetch tweets using Twitter API v2  
- Clean tweet text by removing URLs, mentions, hashtags  
- Analyze sentiment, emotion, and keywords using IBM Watson NLU  
- Save output as `tweets_nlu_analysis.csv`  
- Visualize charts with Streamlit  
- Understand trends in emotions and sentiments over time  

______________________________________

## Project Structure ##

-pro1.py, for Data collection + NLU analysis + CSV creation

-dashboard.py, for StreamLit Visualization

-tweets_nlu_analysis.csv, for getting a twitter dataset to work on

-README.md, for the intro of the project/project documentation

______________________________________


## Tech Stack ##

- Python  
- Tweepy  
- IBM Watson Natural Language Understanding  
- Pandas  
- Matplotlib  
- Streamlit  
- python-dotenv  

______________________________________

## Installation ##

'pip install -r requirements.txt' for installing all the dependencies 
or
'pip install tweepy ibm-watson python-dotenv pandas matplotlib streamlit'

______________________________________

## Environment Variables ##

IBM_NLU_API_KEY=your_ibm_key
IBM_NLU_URL=your_ibm_url
TWITTER_BEARER_TOKEN=your_twittertoken

______________________________________

## How To Run ##

-run the analysis file(first file) to generate the csv file.
-run the dashboard file by executing'streamlit run dashboard.py' in the terminal to see the output.

______________________________________

## Output ##

-Sentiment Dsitribution Bar graph
-Average Emotion Score Bar graph
-Top keywords Bar Graph

______________________________________

## Use Cases ##

-Brand sentiment monitoring
-Social media emoiton/sentiment analysis
-Academic projects

______________________________________

## Notes ##

-Run first .py file before opening the dashboard.
-Keep '.env' private.
-Watson NLU requires an active API subscription
-install required libraries
-make sure all files are in one folder
-⚠️ Twitter API may return 429 Too Many Requests due to rate limits.If this occurs, wait for the reset window before retrying.
______________________________________