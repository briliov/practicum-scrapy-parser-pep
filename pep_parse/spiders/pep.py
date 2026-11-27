from collections.abc import Iterator
import re
from typing import Any

import scrapy
from scrapy.http import Response

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """PEP spider."""

    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response: Response) -> Iterator[Any]:
        """Follow link to numerical index page."""
        numerical_link = response.css(
            'section#numerical-index p a::attr(href)'
        ).get()
        if numerical_link:
            yield response.follow(
                numerical_link, callback=self.parse_numerical_index
            )

    def parse_numerical_index(self, response: Response) -> Iterator[Any]:
        """Parse all PEP links from numerical index table."""
        for tr in response.css('table.pep-zero-table tbody tr'):
            next_page = tr.css('td a::attr(href)').get()
            if next_page:
                yield response.follow(next_page, callback=self.parse_pep)

    def parse_pep(self, response: Response) -> Iterator[PepParseItem]:
        """Parse PEP page details."""
        status = response.css('dt:contains("Status") + dd abbr::text').get()
        title = response.css('h1.page-title::text').get()
        match = re.search(r'PEP\s+(\d+)\s+[–-]\s+(.+)', title or '')
        if not match:
            return
        number, name = match.groups()
        yield PepParseItem(number=number, name=name, status=status)
