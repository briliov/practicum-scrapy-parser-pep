"""Project PEP data exporters."""

from scrapy.exporters import CsvItemExporter

from pep_parse.constants import PEP_CSV_FIELDS


class PepCsvItemExporter(CsvItemExporter):
    """CSV exporter with Russian headers."""

    def start_exporting(self):
        """Write Russian headers to a CSV file."""
        if self.include_headers_line:
            self.csv_writer.writerow(PEP_CSV_FIELDS.values())
            self._headers_not_written = False
