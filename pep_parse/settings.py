"""Settings for PEP project."""

from .constants import FIELD_NAME, FIELD_NUMBER, FIELD_STATUS

BOT_NAME = 'pep_parse'

SPIDER_MODULES = ['pep_parse.spiders']
NEWSPIDER_MODULE = 'pep_parse.spiders'

ADDONS = {}

ROBOTSTXT_OBEY = True

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True
FEED_EXPORT_ENCODING = 'utf-8'
FEED_MODE = 'create'

FEED_EXPORTERS = {
    'csv': 'pep_parse.exporters.PepCsvItemExporter',
}

ITEM_PIPELINES = {
    'pep_parse.pipelines.PepParsePipeline': 300,
}

FEEDS = {
    'results/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': [
            FIELD_NUMBER,
            FIELD_NAME,
            FIELD_STATUS,
        ],
        'overwrite': True,
    }
}
