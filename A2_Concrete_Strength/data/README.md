# Task A2 Dataset — Concrete Compressive Strength

- **Source:** UCI Machine Learning Repository (ID 165)
- **Link:** https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength
- **Citation:** Yeh, I. (1998). Concrete Compressive Strength. UCI Machine Learning Repository. https://doi.org/10.24432/C5PK67.

## How to Load / Download
```python
from ucimlrepo import fetch_ucirepo
concrete = fetch_ucirepo(id=165)
```
The notebook fetches and caches the dataset in `data/concrete.csv` (ignored by git).
