# 📈 AI-Powered Financial Article Analyzer

This project is a web application that leverages the OpenAI API to extract key financial insights from news articles. It provides a streamlined interface for users to input an article URL and receive a structured analysis, including market sentiment, mentioned companies, and an investment outlook.



## Features

- **Automated Data Extraction**: Uses the OpenAI API (GPT-3.5-Turbo) to intelligently parse article text.
- **Structured Insights**: Returns data in a clean JSON format, extracting summary, sentiment, key figures, and more.
- **Streamlined Web Interface**: Built with Streamlit for a simple and effective user experience.
- **Secure API Key Handling**: Uses `python-dotenv` to keep credentials secure.

## Technology Stack

- **Backend**: Python
- **Web Framework**: Streamlit
- **AI/NLP**: OpenAI API
- **Web Scraping**: Requests, BeautifulSoup4

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/financial-analyzer.git](https://github.com/your-username/financial-analyzer.git)
    cd financial-analyzer
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Set up your environment variables:**
    - Create a file named `.env` in the root directory.
    - Add your OpenAI API key to this file:
      ```
      OPENAI_API_KEY="sk-YourSecretKeyGoesHere"
      ```

4.  **Run the application:**
    ```bash
    streamlit run app.py
    ```