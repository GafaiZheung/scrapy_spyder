from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scrapy.crawler import CrawlerProcess

from tutorial.tutorial.spiders.nba_data_spider import NbaDataSpider


def main():
    Path("output").mkdir(exist_ok=True)

    process = CrawlerProcess(
        settings={
            "LOG_LEVEL": "INFO",
            "ROBOTSTXT_OBEY": False,
            "USER_AGENT": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "DEFAULT_REQUEST_HEADERS": {
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
            },
            "FEEDS": {
                "output/nba_team_points.csv": {
                    "format": "csv",
                    "encoding": "utf-8",
                    "overwrite": True,
                },
                "output/nba_team_points.json": {
                    "format": "json",
                    "encoding": "utf-8",
                    "overwrite": True,
                },
            },
        }
    )
    process.crawl(NbaDataSpider)
    process.start()

    df = pd.read_csv("output/nba_team_points.csv")
    df = df.sort_values("pts_per_g", ascending=True)

    plt.figure(figsize=(12, 6))
    bars = plt.barh(df["team"], df["pts_per_g"])
    plt.bar_label(bars, fmt="%.1f", padding=3)
    plt.xlabel("PTS/G")
    plt.ylabel("Team")
    plt.title("NBA Teams Points Per Game (Current Season)")
    plt.tight_layout()
    plt.savefig("output/nba_team_points.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    main()
