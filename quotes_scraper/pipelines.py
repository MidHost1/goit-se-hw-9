# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import json

from quotes_scraper.items import QuoteItem, AuthorItem


class QuotesScraperPipeline:

    def __init__(self):

        self.quotes = []
        self.authors = []

    def process_item(self, item, spider):

        if isinstance(item, QuoteItem):

            self.quotes.append(dict(item))

        elif isinstance(item, AuthorItem):

            self.authors.append(dict(item))

        return item

    def close_spider(self, spider):

        with open(
            "quotes.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.quotes,
                f,
                ensure_ascii=False,
                indent=4
            )

        with open(
            "authors.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.authors,
                f,
                ensure_ascii=False,
                indent=4
            )
