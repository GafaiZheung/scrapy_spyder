import scrapy
from bs4 import BeautifulSoup


class NbaDataSpider(scrapy.Spider):
    name = "nba_data"
    allowed_domains = ["www.teamrankings.com"]

    start_urls = ["https://www.teamrankings.com/nba/stat/points-per-game"]

    async def start(self):
        for url in self.start_urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        soup = BeautifulSoup(response.text, "lxml")
        rows = soup.select("table.tr-table.datatable tbody tr")

        for row in rows:
            cells = row.find_all("td")
            if len(cells) < 3:
                continue

            team = cells[1].get_text(strip=True)
            pts = float(cells[2].get_text(strip=True))

            yield {"team": team, "pts_per_g": pts, "source": response.url}