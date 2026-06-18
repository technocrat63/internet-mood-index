import feedparser


RSS_FEEDS = [
    "https://timesofindia.indiatimes.com/rssfeeds/-2128838597.cms",
    "https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml",
]
def fetch_rss_headlines(city, limit=10):

    headlines = []

    for feed_url in RSS_FEEDS:

        feed = feedparser.parse(feed_url)

        for entry in feed.entries:

            title = entry.title

            if city.lower() in title.lower():
                headlines.append(title)

    return headlines[:limit]