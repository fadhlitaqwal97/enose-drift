from pathlib import Path
import pandas as pd

def load_all(path: str, pattern: str = "*.csv") -> pd.DataFrame:
    p = Path(path)
    files = sorted(p.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No files match {pattern} under {path}")
    return pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
