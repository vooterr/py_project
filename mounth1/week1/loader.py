from __future__ import annotations

from pathlib import Path

import pandas as pd

# transaction_id,date,amount,category,type,merchant,payment_method,city,currency
COLUMNS = [
    'transaction_id',
    'date',
    'amount',
    'category',
    'type',
    'merchant',
    'payment_method',
    'city',
    'currency',
]


def load_transactions(path: str) -> pd.DataFrame:
    'Загружает транзакции с .csv файла'
    # path = Path(path)
    if (not Path(path).exists()):
        raise FileNotFoundError
    data = pd.read_csv(path)
    columns = data.columns
    for col in COLUMNS:
        if col not in columns:
            raise ValueError
    data['date'] = pd.to_datetime(data['date'], errors='coerce')
    # Вывод размера по вертикали и горизонтали
    print(data.shape)
    # Вывод 5 первых строк
    print(data.head())
    # Вывод NaT в датах
    # date_NaT = data[data['date'].isna()]
    print('Строк с некорректной датой:', data['date'].isna().sum())


if (__name__ == '__main__'):
    load_transactions('data/transactions_1000.csv')
