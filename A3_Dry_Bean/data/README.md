# Task A3 Dataset — Dry Bean Dataset

- **Source:** UCI Machine Learning Repository (ID 602)
- **Link:** https://archive.ics.uci.edu/dataset/602/dry+bean+dataset
- **Citation:** Koklu, M., & Ozkan, I. A. (2020). Dry Bean Dataset. UCI Machine Learning Repository. https://doi.org/10.24432/C50S4B.

## How to Load / Download
```python
from ucimlrepo import fetch_ucirepo
dry_bean = fetch_ucirepo(id=602)
```
The notebook fetches and caches the dataset in `data/dry_bean.csv` (ignored by git).
