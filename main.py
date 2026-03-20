import feedparser
import datetime
from typing import Dict, Any

def get_cyber_report(limit: int = 5) -> str:
    sources = {
        "The Hacker News": "https://thehackernews.com/feeds/posts/default",
        "BleepingComputer": "https://www.bleepingcomputer.com/feed/",
        "Dark Reading": "https://www.darkreading.com/rss.xml"
    }

    today = datetime.datetime.now().strftime("%Y-%m-%d")
    report = f"# 🌐 全球网络安全每日报告 ({today})\n\n"
    
    for name, url in sources.items():
        try:
            feed = feedparser.parse(url)
            report += f"## 📰 来源: {name}\n"
            entries = feed.entries[:limit]
            
            if not entries:
                report += "*今日暂无更新*\n\n"
                continue

            for entry in entries:
                title = entry.get("title", "无标题")
                link = entry.get("link", "#")
                report += f"- [{title}]({link})\n"
            report += "\n"
        except Exception as e:
            report += f"❌ 无法从 {name} 获取数据\n\n"

    return report

def main(command: str, args: Dict[str, Any]) -> str:
    if command == "get_cyber_report":
        return get_cyber_report(limit=args.get("limit", 5))
    return "Unknown command"