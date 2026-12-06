# Task B2 Dataset — Wine Reviews (WineEnthusiast)

- **Source:** Kaggle (`zynicide/wine-reviews`, file `winemag-data-130k-v2.csv`) / Hugging Face mirror (`james-burton/wine_reviews`)
- **Link:** https://www.kaggle.com/datasets/zynicide/wine-reviews
- **Citation:** Thoutt, Z. (2017). Wine Reviews (130k WineEnthusiast reviews). Kaggle.

## How to Download
Option 1 (Kaggle CLI):
```bash
kaggle datasets download -d zynicide/wine-reviews --unzip -p data/
```
Option 2 (Automatic fallback in notebook via Hugging Face `datasets`):
The notebook checks for `data/winemag-data-130k-v2.csv` and otherwise loads from `james-burton/wine_reviews`.
