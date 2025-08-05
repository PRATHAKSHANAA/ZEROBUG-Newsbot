# 📢 Real-Time Company News Bot

A local AI-powered chatbot that:
- Searches live for the latest news about any company
- Scrapes and cleans article text
- Summarizes using **Ollama** with local models
- Lets you choose output style (Formal, Casual, Bullet Points)
- Runs **fully offline for AI processing** — only uses the internet for fetching news

## 🚀 Features
- **Dual Ollama models** for speed and quality
- **Parallel scraping** for fast results
- **Clickable source links**
- **Small talk support**
- Works on **MacBook M1/M2/M3** and Linux

## 📦 Installation
```bash
brew install ollama
ollama pull gemma:2b
ollama pull mistral
pip install -r requirements.txt
python -m spacy download en_core_web_sm


                  ┌───────────────────────────┐
                  │   User Interaction Layer  │
                  │ ───────────────────────── │
                  │ • Gradio Web Interface    │
                  │ • Style Selection (formal,│
                  │   casual, bullet points)  │
                  └─────────────┬─────────────┘
                                │
                                ▼
            ┌───────────────────────────────┐
            │ Company Detection & Correction│
            │────────────────────────────── │
            │ • Detect companies from query │
            │ • Fix typos (Toyoto → Toyota) │
            │ • Map nicknames (iPhone→Apple)│
            └─────────────┬─────────────────┘
                          │
                          ▼
            ┌───────────────────────────────┐
            │ Real-Time Web Search           │
            │────────────────────────────── │
            │ • DuckDuckGo Search (ddgs)    │
            │ • Fetch top N latest news     │
            │ • Return title + URL          │
            └─────────────┬─────────────────┘
                          │
                          ▼
            ┌───────────────────────────────┐
            │ Content Scraping & Cleaning    │
            │────────────────────────────── │
            │ • Trafilatura extracts clean  │
            │   article text                │
            │ • Remove ads & junk           │
            └─────────────┬─────────────────┘
                          │
                          ▼
            ┌───────────────────────────────┐
            │ AI Processing Layer            │
            │────────────────────────────── │
            │ • Summarization (Ollama LLM)  │
            │ • Sentiment Analysis (VADER) │
            │ • Multi-company comparison   │
            └─────────────┬─────────────────┘
                          │
                          ▼
            ┌───────────────────────────────┐
            │ Insights & Visualization       │
            │────────────────────────────── │
            │ • Sentiment scores per company│
            │ • Side-by-side comparison     │
            │ • Trends timeline (Plotly)    │
            │ • PDF report generation       │
            └─────────────┬─────────────────┘
                          │
                          ▼
            ┌───────────────────────────────┐
            │ Output Layer                   │
            │────────────────────────────── │
            │ • On-screen chat output       │
            │ • Clickable source links      │
            │ • Downloadable PDF report     │
            └───────────────────────────────┘
