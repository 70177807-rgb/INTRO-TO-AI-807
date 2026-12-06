# Task C1 Dataset — OPUS-100 English–Urdu Parallel Corpus

- **Source:** Hugging Face (`Helsinki-NLP/opus-100`, config `en-ur`)
- **Link:** https://huggingface.co/datasets/Helsinki-NLP/opus-100
- **Pretrained Baseline Model:** https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
- **Citation:** Zhang, B., Williams, P., Titov, I., & Sennrich, R. (2020). Improving Massively Multilingual Neural Machine Translation and Zero-Shot Translation. ACL 2020.

## How to Load / Download
```python
from datasets import load_dataset
ds = load_dataset("Helsinki-NLP/opus-100", "en-ur")
```
The notebook caches the cleaned subset locally under `data/` (excluded from Git).
