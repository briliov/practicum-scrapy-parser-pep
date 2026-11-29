"""Module with constants for peoject PEP."""

from pathlib import Path

BASE_DIR = Path(__file__).parent.parent


FIELD_NUMBER = 'number'
FIELD_NAME = 'name'
FIELD_STATUS = 'status'


PEP_CSV_FIELDS = {
    FIELD_NUMBER: 'Номер',
    FIELD_NAME: 'Название',
    FIELD_STATUS: 'Статус',
}
