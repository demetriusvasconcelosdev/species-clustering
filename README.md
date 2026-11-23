# Análise de Grupos Taxonômicos

Explore ten groups of synthetic species with Ward linkage and a dendrogram.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Use numeric trait columns.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.
