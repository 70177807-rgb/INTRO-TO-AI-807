# AI-101 Machine Learning Assignment — Three Data Modalities (All 9 Tasks)

| Field | Details |
|---|---|
| **Student Name** | Abdullah Masood |
| **Roll Number** | `70177807` |
| **Section** | BSRAI-B (5th Semester) |
| **Course** | AI-101 Introduction to Artificial Intelligence (Fall 2026) |
| **Instructor** | Dr. Muhammad Awais, AI Architect — Department of Intelligent Systems, The University of Lahore |
| **Repository** | https://github.com/70177807-rgb/AI101-ML-Assignment-70177807 |

---

## Graded & Bonus Task Selection

All **9 tasks** across all three data modalities have been completed, executed end-to-end, and documented with two-page IEEE double-column reports.

- **Three Graded Tasks (1 per pool):** **`A2`** (Pool A), **`B1`** (Pool B), **`C3`** (Pool C)
- **Six Bonus Tasks:** **`A1`**, **`A3`**, **`B2`**, **`B3`**, **`C1`**, **`C2`**

---

## Summary of Deliverables & Verified Test-Set Results

| Pool | Task ID | Role | Best Model / Key Result | Notebook | 2-Page Report | Dataset Guide |
|---|---|---|---|---|---|---|
| **A (Numerical)** | **A1** | Bonus | Tuned SVM (RBF): Acc `0.9825`, Recall `0.9524`, F1 `0.9756`, ROC-AUC `0.9960` | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [70177807_A1_Report.pdf](A1_Breast_Cancer/report/70177807_A1_Report.pdf) | [data/README.md](A1_Breast_Cancer/data/README.md) |
| **A (Numerical)** | **A2** | **Graded** | Gradient Boosting (Engineered): RMSE `4.25 MPa`, MAE `2.82 MPa`, $R^2$ `0.9299` | [A2_notebook.ipynb](A2_Concrete_Strength/A2_notebook.ipynb) | [70177807_A2_Report.pdf](A2_Concrete_Strength/report/70177807_A2_Report.pdf) | [data/README.md](A2_Concrete_Strength/data/README.md) |
| **A (Numerical)** | **A3** | Bonus | Tuned SVM-RBF (`None`): Acc `0.9265`, Macro-F1 `0.9366`, 8-PC PCA `0.9366` | [A3_notebook.ipynb](A3_Dry_Bean/A3_notebook.ipynb) | [70177807_A3_Report.pdf](A3_Dry_Bean/report/70177807_A3_Report.pdf) | [data/README.md](A3_Dry_Bean/data/README.md) |
| **B (Mixed)** | **B1** | **Graded** | Calibrated Linear SVM (Combined): Fraud F1 `0.8618`, PR-AUC `0.9424`, ROC-AUC `0.9916` | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [70177807_B1_Report.pdf](B1_Fake_Job_Postings/report/70177807_B1_Report.pdf) | [data/README.md](B1_Fake_Job_Postings/data/README.md) |
| **B (Mixed)** | **B2** | Bonus | Ridge Regression (Combined, deduplicated): MAE `1.1490`, RMSE `1.4702`, $R^2$ `0.7834` | [B2_notebook.ipynb](B2_Wine_Reviews/B2_notebook.ipynb) | [70177807_B2_Report.pdf](B2_Wine_Reviews/report/70177807_B2_Report.pdf) | [data/README.md](B2_Wine_Reviews/data/README.md) |
| **B (Mixed)** | **B3** | Bonus | Balanced LogReg (5-class): Macro-F1 `0.4886`, Ord. MAE `0.4401`; 3-class Acc `0.8193`, Macro-F1 `0.6452` | [B3_Clothing_Reviews/B3_notebook.ipynb](B3_Clothing_Reviews/B3_notebook.ipynb) | [70177807_B3_Report.pdf](B3_Clothing_Reviews/report/70177807_B3_Report.pdf) | [data/README.md](B3_Clothing_Reviews/data/README.md) |
| **C (Seq2Seq)** | **C1** | Bonus | Bi-GRU + Bahdanau (Beam $k=4$): `2.63` BLEU / `15.37` chrF; MarianMT: `26.70` BLEU / `44.22` chrF | [C1_notebook.ipynb](C1_English_Urdu_NMT/C1_notebook.ipynb) | [70177807_C1_Report.pdf](C1_English_Urdu_NMT/report/70177807_C1_Report.pdf) | [data/README.md](C1_English_Urdu_NMT/data/README.md) |
| **C (Seq2Seq)** | **C2** | Bonus | Fine-tuned `t5-small`: ROUGE-1 `23.61`, ROUGE-2 `4.63`, ROUGE-L `17.91` (vs. Lead-1 `16.76/1.62/12.36`) | [C2_notebook.ipynb](C2_News_Summarisation/C2_notebook.ipynb) | [70177807_C2_Report.pdf](C2_News_Summarisation/report/70177807_C2_Report.pdf) | [data/README.md](C2_News_Summarisation/data/README.md) |
| **C (Seq2Seq)** | **C3** | **Graded** | ResNet-50 Merge LSTM (Beam $k=5$): BLEU-1 `61.46`, BLEU-4 `20.61` (vs. EffNet-B0 `20.03`) | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [70177807_C3_Report.pdf](C3_Image_Captioning/report/70177807_C3_Report.pdf) | [data/README.md](C3_Image_Captioning/data/README.md) |

---

## Repository Structure

```text
AI101-ML-Assignment-70177807/
├── README.md
├── AI_DISCLOSURE.md
├── requirements.txt
├── .gitignore
├── A1_Breast_Cancer/         # Pool A1 (notebook, figures/, report/, data/README.md)
├── A2_Concrete_Strength/     # Pool A2
├── A3_Dry_Bean/              # Pool A3
├── B1_Fake_Job_Postings/     # Pool B1
├── B2_Wine_Reviews/          # Pool B2
├── B3_Clothing_Reviews/      # Pool B3
├── C1_English_Urdu_NMT/      # Pool C1
├── C2_News_Summarisation/    # Pool C2
└── C3_Image_Captioning/      # Pool C3
```

---

## How to Reproduce

1. **Create a Python 3.11 environment and install dependencies:**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Datasets:** Large raw datasets and model weights (`data/`, `*.pt`, `*.csv`, `*.npz`) are excluded via `.gitignore` per assignment guidelines. Follow each folder's `data/README.md` or simply run the notebook top-to-bottom (every notebook automatically fetches UCI / Hugging Face datasets when local caches are absent).
3. **Execute any notebook:**
   ```bash
   jupyter nbconvert --to notebook --execute --inplace <TaskFolder>/<TaskID>_notebook.ipynb
   ```
4. **Random Seed & Hardware:** All experiments fix `RANDOM_SEED = 42` across NumPy, scikit-learn, and PyTorch (`16-core CPU` environment).
5. **AI Use Disclosure:** See [AI_DISCLOSURE.md](AI_DISCLOSURE.md) and the closing section of each two-page report.
