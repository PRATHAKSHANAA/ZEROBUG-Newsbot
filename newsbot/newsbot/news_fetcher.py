from ddgs import DDGS
import asyncio
import aiohttp
import trafilatura
from utils.text_cleaner import clean_text

def search_news(company: str, max_results=3):
    """
    Search for the latest news using DuckDuckGo Search (ddgs).
    Returns a list of dicts: {title, link}
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.news(
                query=f"{company} latest news",
                max_results=max_results
            ))
        
        news_list = []
        for r in results:
            title = r.get("title", "").strip()
            link = r.get("url", "").strip()
            if title and link:
                news_list.append({"title": title, "link": link})

        if not news_list:
            print(f"⚠️ No news results found for: {company}")
        return news_list

    except Exception as e:
        print(f"❌ Error searching news for {company}: {e}")
        return []

async def fetch_article(session, url):
    """
    Asynchronously fetch and clean article text from a given URL.
    """
    try:
        async with session.get(url, timeout=8) as resp:
            if resp.status == 200:
                html = await resp.text()
                text = trafilatura.extract(html)
                if text:
                    return clean_text(text)
    except Exception as e:
        print(f"⚠️ Failed to fetch article: {url} — {e}")
    return None

async def scrape_articles(urls):
    """
    Asynchronously scrape multiple article URLs.
    """
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_article(session, url) for url in urls]
        return await asyncio.gather(*tasks)

def get_clean_articles(links):
    """
    Synchronous wrapper to get cleaned articles for given links.
    """
    return asyncio.run(scrape_articles(links))
