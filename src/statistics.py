import pandas as pd


def dataset_summary(df: pd.DataFrame):

    return {
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing values": int(df.isna().sum().sum()),
        "Duplicates": int(df.duplicated().sum())
    }


def descriptive_statistics(df: pd.DataFrame):

    return df.describe()


def correlation_matrix(df: pd.DataFrame):

    return df.select_dtypes(include="number").corr()