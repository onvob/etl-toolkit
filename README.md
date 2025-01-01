# etl-toolkit

Modular Python ETL pipeline for CSV, JSON, and Parquet transformations

## Installation

```bash
pip install -e ".[dev]"
```

## Usage

```python
from etl-toolkit.core import load_config, read_csv, read_json
from etl-toolkit.transforms.pipeline import Pipeline

config = load_config("config.json")
```

## Supported Formats

| Format  | Reader        | Writer |
|---------|---------------|--------|
| CSV     | `read_csv`   | -      |
| JSON    | `read_json`  | -      |
| Parquet | -             | -      |

> Parquet support is planned for v0.2.0.
