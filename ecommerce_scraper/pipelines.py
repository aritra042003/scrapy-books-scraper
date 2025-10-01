class EcommerceScraperPipeline:
    def process_item(self, item, spider):
        # Clean price (remove £)
        item["price"] = item["price"].replace("£", "").strip()
        # Normalize availability
        item["availability"] = "In Stock" if "In stock" in item["availability"] else "Out of Stock"
        return item
