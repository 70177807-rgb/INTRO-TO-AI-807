# Task C2 Dataset — XSum (Extreme Summarisation)

- **Source:** Hugging Face (`EdinburghNLP/xsum`)
- **Link:** https://huggingface.co/datasets/EdinburghNLP/xsum
- **Citation:** Narayan, S., Cohen, S. B., & Lapata, M. (2018). Don't Give Me the Details, Just the Summary! Topic-Aware Convolutional Neural Networks for Extreme Summarization. EMNLP 2018.

## How to Load / Download
```python
from datasets import load_dataset
ds = load_dataset("EdinburghNLP/xsum")
```
The notebook samples the fixed-seed 20,000 / 1,000 / 1,000 splits from the official train/validation/test splits.
