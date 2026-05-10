import scrapy

from quotes_scraper.items import QuoteItem, AuthorItem


class QuotesSpider(scrapy.Spider):

    name = "quotes"

    start_urls = [
        "http://quotes.toscrape.com/"
    ]

    authors_seen = set()

    def parse(self, response):

        quotes = response.css("div.quote")

        for quote in quotes:

            quote_item = QuoteItem()

            quote_item["tags"] = quote.css(
                "div.tags a.tag::text"
            ).getall()

            quote_item["author"] = quote.css(
                "small.author::text"
            ).get()

            quote_item["quote"] = quote.css(
                "span.text::text"
            ).get()

            yield quote_item

            author_link = quote.css(
                "span a::attr(href)"
            ).get()

            author_name = quote_item["author"]

            if author_name not in self.authors_seen:

                self.authors_seen.add(author_name)

                yield response.follow(
                    author_link,
                    callback=self.parse_author
                )

        next_page = response.css(
            "li.next a::attr(href)"
        ).get()

        if next_page:

            yield response.follow(
                next_page,
                callback=self.parse
            )

    def parse_author(self, response):

        author_item = AuthorItem()

        author_item["fullname"] = response.css(
            "h3.author-title::text"
        ).get().strip()

        author_item["born_date"] = response.css(
            ".author-born-date::text"
        ).get()

        author_item["born_location"] = response.css(
            ".author-born-location::text"
        ).get()

        author_item["description"] = response.css(
            ".author-description::text"
        ).get().strip()

        yield author_item