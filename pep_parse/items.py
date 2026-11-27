"""Items for PEP parse project."""

import scrapy


class PepParseItem(scrapy.Item):
    """PEP parse Item."""

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
