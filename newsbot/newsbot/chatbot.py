from utils.company_detector import extract_companies  # fixed function name
from news_fetcher import search_news
from sentiment import analyze_sentiment
import datetime
import plotly.graph_objects as go


def build_timeline_chart(company, news_items):
    """
    Simple demo chart showing news mentions over recent days.
    (Currently uses fake counts; can be expanded for real-time counts.)
    """
    dates = [datetime.date.today() - datetime.timedelta(days=i) for i in range(len(news_items))]
    counts = [len(news_items)] * len(news_items)

    fig = go.Figure()
    fig.add_trace(go.Bar(x=dates, y=counts, name="News Mentions"))
    fig.update_layout(title=f"{company} News Timeline",
                      xaxis_title="Date",
                      yaxis_title="Mentions")
    return fig


def get_company_news(company: str, style: str) -> dict:
    """
    Fetch and structure latest news for one company.
    """
    search_results = search_news(company)
    if not search_results:
        return {"company": company, "headlines": [], "sentiment": "Neutral", "score": 0}

    headlines = []
    total_score = 0
    for res in search_results:
        label, score = analyze_sentiment(res["title"])
        total_score += score
        headlines.append({
            "title": res["title"],
            "link": res["link"],
            "sentiment": label,
            "score": score
        })

    avg_score = round(total_score / len(headlines), 1) if headlines else 0
    avg_label, _ = analyze_sentiment(" ".join([h["title"] for h in headlines]))

    return {
        "company": company,
        "headlines": headlines,
        "sentiment": avg_label,
        "score": avg_score
    }


def build_comparison_table(company_reports):
    """
    Build Markdown comparison table for multiple companies.
    """
    table = "| Company | Sentiment | Score | Big News |\n|---------|-----------|-------|----------|\n"
    for report in company_reports:
        big_news = report["headlines"][0]["title"] if report["headlines"] else "No major news"
        table += f"| {report['company']} | {report['sentiment']} | {report['score']}% | {big_news} |\n"
    return table


def chatbot_response(user_input: str, style: str):
    """
    Main chatbot logic for handling greetings, company detection, and news fetching.
    """
    user_lower = user_input.lower().strip()

    # Friendly greetings
    if user_lower in ["hi", "hello", "hey", "yo", "sup"]:
        return "👋 Hey there! Ready to fetch the latest headlines for you."

    # Detect company names dynamically
    companies = extract_companies(user_input)
    if not companies:
        return "❌ I couldn't detect a company name. Please try again."

    # Fetch structured reports for all detected companies
    company_reports = [get_company_news(c, style) for c in companies]

    output = ""
    # Build comparison table if more than one company
    if len(company_reports) > 1:
        output += "## 📊 Multi-Company Comparison\n"
        output += build_comparison_table(company_reports) + "\n\n"

    # Add detailed sections for each company
    for report in company_reports:
        output += f"## 📰 {report['company']} — {report['sentiment']} ({report['score']}%)\n"
        for h in report["headlines"]:
            output += f"- **{h['title']}** ([Read more]({h['link']})) — {h['sentiment']} ({h['score']}%)\n"
        output += "\n"

    return output
