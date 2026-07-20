import pandas as pd


def missing_values(df: pd.DataFrame) -> pd.Series:
    return df.isna().sum()


def duplicate_rows(df: pd.DataFrame) -> int:
    return df.duplicated().sum()


def numeric_columns(df):
    return df.select_dtypes(include="number").columns.tolist()


def categorical_columns(df):
    return df.select_dtypes(exclude="number").columns.tolist()