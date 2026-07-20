from pathlib import Path

import pandas as pd


def load_data(path: Path) -> pd.DataFrame:
    """Load a CSV dataset."""

    if not path.exists():
        raise FileNotFoundError(path)

    return pd.read_csv(path)