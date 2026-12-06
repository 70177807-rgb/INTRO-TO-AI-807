# Task C3 Dataset — Flickr8k Image Captioning

- **Source:** Kaggle (`adityajn105/flickr8k`) / Hugging Face mirror (`jxie/flickr8k`)
- **Link:** https://www.kaggle.com/datasets/adityajn105/flickr8k
- **Citation:** Hodosh, M., Young, P., & Hockenmaier, J. (2013). Framing Image Description as a Ranking Task: Data, Models and Evaluation Metrics. JAIR, 47, 853–899.

## How to Download
Option 1 (Kaggle CLI):
```bash
kaggle datasets download -d adityajn105/flickr8k --unzip -p data/
```
Option 2 (Automatic fallback via Hugging Face `datasets`):
The notebook checks `data/Images` + `data/captions.txt` and otherwise downloads from `jxie/flickr8k` (`datasets.load_dataset("jxie/flickr8k")`), caching extracted image features locally under `data/` (excluded from Git).
