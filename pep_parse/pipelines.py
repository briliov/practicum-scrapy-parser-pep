import csv
import datetime as dt

from .constants import BASE_DIR
from .items import PepParseItem


class PepParsePipeline:
    def open_spider(self, spider):
        self.count: int = 0
        self.status_count: dict = {}

    def process_item(self, item: PepParseItem, spider) -> PepParseItem:
        status = item['status']
        self.status_count[status] = self.status_count.get(status, 0) + 1
        return item

    def close_spider(self, spider):
        results_dir = BASE_DIR / 'results'
        results_dir.mkdir(exist_ok=True)
        now: str = dt.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        file_path = results_dir / f'status_summary_{now}.csv'
        with open(file_path, mode='w', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(
                [
                    ('Статус', 'Количество'),
                    *self.status_count.items(),
                    ('Total', sum(self.status_count.values())),
                ]
            )
