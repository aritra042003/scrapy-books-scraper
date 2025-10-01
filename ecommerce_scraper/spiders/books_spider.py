import scrapy
from ecommerce_scraper.items import EcommerceScraperItem

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["http://books.toscrape.com/catalogue/category/books_1/index.html"]

    def parse(self, response):
        for book in response.css("article.product_pod"):
            item = EcommerceScraperItem()
            item["title"] = book.css("h3 a::attr(title)").get()
            item["price"] = book.css("p.price_color::text").get()
            item["availability"] = book.css("p.availability::text").get().strip()
            item["url"] = response.urljoin(book.css("h3 a::attr(href)").get())
            yield item

        # Pagination
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
