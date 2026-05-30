"""
rss_fetcher.py
複数メディアのRSSフィードから記事を取得してJSONに保存するスクリプト
"""

import feedparser
import json
import os
from datetime import datetime, timezone

# ----------------------------------------
# 対象メディアとRSSフィードのURL
# ----------------------------------------
FEEDS = {
    "BBC": "http://feeds.bbci.co.uk/news/world/rss.xml",
    "CNN": "http://rss.cnn.com/rss/edition_world.rss",
    "AlJazeera": "https://www.aljazeera.com/xml/rss/all.xml",
    "FoxNews": "https://moxie.foxnews.com/google-publisher/world.xml",
    "Reuters": "https://feeds.reuters.com/reuters/worldNews",
}

# 保存先フォルダ
OUTPUT_DIR = "data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "articles.json")


def fetch_feed(media_name: str, feed_url: str) -> list[dict]:
    """
    RSSフィードを取得して記事リストを返す
    """
    print(f"[{media_name}] 取得中... {feed_url}")
    
    feed = feedparser.parse(feed_url)
    
    articles = []
    for entry in feed.entries:
        article = {
            "media": media_name,
            "title": entry.get("title", ""),
            "url": entry.get("link", ""),
            "summary": entry.get("summary", ""),
            "published": entry.get("published", ""),
            "fetched_at": datetime.now(timezone.utc).isoformat(),
        }
        articles.append(article)
    
    print(f"  → {len(articles)} 件取得")
    return articles


def save_to_json(articles: list[dict], filepath: str):
    """
    記事リストをJSONファイルに保存する
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 保存完了: {filepath} ({len(articles)} 件)")


def main():
    all_articles = []
    
    for media_name, feed_url in FEEDS.items():
        try:
            articles = fetch_feed(media_name, feed_url)
            all_articles.extend(articles)
        except Exception as e:
            print(f"  ⚠️  [{media_name}] エラー: {e}")
    
    save_to_json(all_articles, OUTPUT_FILE)
    
    # 簡単な確認表示
    print("\n--- 取得結果サマリー ---")
    for media in FEEDS.keys():
        count = sum(1 for a in all_articles if a["media"] == media)
        print(f"  {media}: {count} 件")


if __name__ == "__main__":
    main()
