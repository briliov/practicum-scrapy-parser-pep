"""PEP spider module."""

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
    start_urls = [f'https://{domain}/' for domain in allowed_domains]

    def parse(self, response: Response, **kwargs: Any) -> Iterator[Any]:
        """Follow link to numerical index page."""
        numerical_link = response.css(
            'section#numerical-index p a::attr(href)',
        ).get()
        if not numerical_link:
            raise ValueError(
                f'Numerical index link ({numerical_link}) not found.',
            )
        yield response.follow(
            numerical_link,
            callback=self.parse_numerical_index,
        )

    def parse_numerical_index(self, response: Response) -> Iterator[Any]:
        """Parse all PEP links from numerical index table."""
        rows = response.css('table.pep-zero-table tbody tr')
        if not rows:
            raise ValueError('PEP table on numerical index page not found.')
        for tr in rows:
            next_page = tr.css('td a::attr(href)').get()
            if not next_page:
                raise ValueError(f'Next page ({next_page}) not found.')
            yield response.follow(next_page, callback=self.parse_pep)

    def parse_pep(self, response: Response) -> Iterator[PepParseItem]:
        """Parse PEP page details."""
        status = response.css('dt:contains("Status") + dd abbr::text').get()
        if not status:
            raise ValueError(f'Status not found on {response.url}.')
        title = (
            response.xpath('string(//h1[@class="page-title"])').get().strip()
        )
        match = re.search(r'PEP\s+(\d+)\s+[–-]\s+(.+)', title or '')
        if not match:
            raise ValueError(f'Could not parse title: {title!r}.')

        number, name = match.groups()
        yield PepParseItem(number=number, name=name, status=status)
