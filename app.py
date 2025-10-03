import streamlit as st
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import json
from dotenv import load_dotenv
import os

# --- 1. SETUP ---
# Load environment variables (your OpenAI API key)
load_dotenv()

# Initialize the OpenAI client
# It will automatically look for the OPENAI_API_KEY in your .env file
try:
    client = OpenAI()
except Exception as e:
    st.error(f"Error initializing OpenAI client: {e}. Make sure your API key is set in the .env file.")
    st.stop() # Stop the app if the client can't be initialized

# --- 2. BACKEND LOGIC ---
def get_article_text(url):
    """Fetches and extracts the main text content from a news article URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all paragraph tags (<p>) and join their text
        # This is a simple approach and might need refinement for complex sites
        paragraphs = soup.find_all('p')
        article_text = ' '.join([p.get_text() for p in paragraphs])
        return article_text
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching URL: {e}")
        return None

def extract_financial_insights(text):
    """Uses OpenAI API to analyze text and extract financial insights."""
    if not text:
        return None

    # This is our "prompt engineering" part. We tell the AI exactly what to do.
    prompt = f"""
    As a senior financial analyst, analyze the following news article text.
    Extract the key financial insights and present them in a structured JSON format.
    The JSON object should have the following keys:
    - "summary": A concise summary of the article (2-3 sentences).
    - "sentiment": The overall market sentiment (e.g., "Bullish", "Bearish", "Neutral").
    - "mentioned_companies": A list of company names or stock tickers mentioned.
    - "key_financial_data": A list of any specific financial figures or metrics mentioned (e.g., revenue, profit margins, stock price changes).
    - "investment_outlook": A brief outlook or potential impact on investment decisions based *only* on the information in the article.

    Article Text:
    ---
    {text[:4000]} 
    ---
    
    Provide only the JSON object as the output.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # You can also use "gpt-4" for higher quality
            messages=[
                {"role": "system", "content": "You are a financial analyst AI that provides structured JSON output."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"} # Use JSON mode for reliable output
        )
        # The API returns a string, so we parse it into a Python dictionary
        insights = json.loads(response.choices[0].message.content)
        return insights
    except Exception as e:
        st.error(f"An error occurred with the OpenAI API: {e}")
        return None

# --- 3. FRONTEND (STREAMLIT UI) ---
st.set_page_config(page_title="Financial Article Analyzer", layout="wide")
st.title("📈 Financial Data Extraction Tool")
st.markdown("Enter the URL of a financial news article to extract key insights using AI.")

# Input field for the URL
url = st.text_input("Article URL", placeholder="https://www.example.com/financial-news-article")

# Analyze button
if st.button("Analyze Article", type="primary"):
    if url:
        with st.spinner("Fetching article and analyzing... This may take a moment."):
            article_text = get_article_text(url)
            
            if article_text:
                insights = extract_financial_insights(article_text)
                
                if insights:
                    st.success("Analysis Complete!")
                    
                    st.subheader("📝 Summary")
                    st.write(insights.get("summary", "N/A"))
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("📊 Market Sentiment")
                        st.info(insights.get("sentiment", "N/A"))
                    
                    with col2:
                        st.subheader("🏢 Mentioned Companies")
                        companies = insights.get("mentioned_companies", [])
                        if companies:
                            for company in companies:
                                st.markdown(f"- {company}")
                        else:
                            st.write("N/A")
                            
                    st.subheader("💰 Key Financial Data")
                    data_points = insights.get("key_financial_data", [])
                    if data_points:
                        for point in data_points:
                            st.markdown(f"- {point}")
                    else:
                        st.write("N/A")

                    st.subheader("💡 Investment Outlook")
                    st.write(insights.get("investment_outlook", "N/A"))
    else:
        st.warning("Please enter a URL to analyze.")