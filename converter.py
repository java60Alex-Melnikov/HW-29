import pandas as pd
from typing import Iterable


def enumerator(values: Iterable[str]) -> dict[str, int]:
    return {value: index for index, value in enumerate(values)}

def columnsMapper(columnsStr: list[str], df: pd.DataFrame) -> dict[str, dict[str, int]]:
    return {col: enumerator(df[col].unique()) for col in columnsStr}

def convertX(df: pd.DataFrame, mapper: dict[str, dict[str, int]]) -> pd.DataFrame:
    for col, mapping in mapper.items():
        df[col] = df[col].map(mapping)
    return df