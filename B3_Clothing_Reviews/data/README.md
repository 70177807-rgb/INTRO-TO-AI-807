# Task B3 Dataset — Women's E-Commerce Clothing Reviews

- **Source:** Kaggle (`nicapotato/womens-ecommerce-clothing-reviews`) / Hugging Face mirror (`saattrupdan/womens-clothing-ecommerce-reviews`)
- **Link:** https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews
- **Citation:** Brooks, N. (2018). Women's E-Commerce Clothing Reviews. Kaggle.

## How to Download
Option 1 (Kaggle CLI):
```bash
kaggle datasets download -d nicapotato/womens-ecommerce-clothing-reviews --unzip -p data/
```
Option 2 (Automatic fallback in notebook via Hugging Face `datasets`):
The notebook checks for `data/Womens Clothing E-Commerce Reviews.csv` and otherwise loads from `saattrupdan/womens-clothing-ecommerce-reviews`.
