BOT_NAME = "ecommerce_scraper"

SPIDER_MODULES = ["ecommerce_scraper.spiders"]
NEWSPIDER_MODULE = "ecommerce_scraper.spiders"

ROBOTSTXT_OBEY = True

# Avoid detection
CONCURRENT_REQUESTS = 5
DOWNLOAD_DELAY = 2

# Random User-Agent
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"

# Pipelines
ITEM_PIPELINES = {
   "ecommerce_scraper.pipelines.EcommerceScraperPipeline": 300,
}

# Save output automatically
FEEDS = {
    "output/books.csv": {"format": "csv"},
}
