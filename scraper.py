import feedparser
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

def fetch_financial_news(rss_url="https://finance.yahoo.com/news/rssindex"):
    """
    Fetches the latest financial news from the provided RSS URL.
    Returns a pandas DataFrame.
    """
    feed = feedparser.parse(rss_url)
    
    news_data = []
    
    for entry in feed.entries:
        # Extract title
        title = entry.get('title', '')
        
        # Extract link
        link = entry.get('link', '')
        
        # Extract published date
        published = entry.get('published', '')
        try:
            # Parse date if possible
            if published:
                dt = datetime.strptime(published[:25], "%a, %d %b %Y %H:%M:%S")
                published = dt.strftime("%Y-%m-%d %H:%M:%S")
        except:
            pass
            
        # Extract description (using bs4 to remove potential HTML tags)
        summary_html = entry.get('summary', '')
        summary = BeautifulSoup(summary_html, "html.parser").get_text() if summary_html else ""
        
        news_data.append({
            "Title": title,
            "Summary": summary,
            "Published": published,
            "Link": link
        })
        
    return pd.DataFrame(news_data)

if __name__ == '__main__':
    df = fetch_financial_news()
    print(df.head())
