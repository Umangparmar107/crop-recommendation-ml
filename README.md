# Crop Recommendation with scikit-learn

This project is a machine-learning upgrade for the crop recommender in [AgriSense](https://github.com/Umangparmar107/Agrisense-project). It takes a farm's soil nitrogen (N), phosphorus (P) and potassium (K), soil pH, temperature, humidity and rainfall, and ranks 22 crops by probability. The model is trained on the public [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) and compared directly with AgriSense's existing hand-written model.

**Results at a glance.** Every number below was measured in [`crop_recommendation.ipynb`](crop_recommendation.ipynb) and saved in [`results/`](results/).

- Six scikit-learn models were compared with 5-fold stratified cross-validation. **Gaussian Naive Bayes** was chosen by a rule fixed in advance.
- On 440 held-out test rows it scores **0.9955 accuracy** and **0.9954 macro F1**: 438 of the 440 rows are correct.
- 400 of those test rows are crops that AgriSense also knows. On them, AgriSense's hand-written recommender ranks the correct crop first in **14.5%** of rows (58 of 400). The new model does it in **99.5%** (398 of 400).

![Hand-written recommender vs scikit-learn on the same 400 test rows](images/agrisense_vs_ml.png)

## The problem

AgriSense recommends crops with `predict_crops()`. The function measures a weighted Euclidean distance from the farmer's readings to 204 hand-written reference rows covering 60 crops, with feature weights picked by hand. It needs no training data, but that also means there is no way to measure how accurate it is or to improve it from data.

This project:

1. explores a public labelled dataset,
2. trains and compares six classifiers in a pipeline that keeps test data out of training,
3. scores AgriSense's existing recommender on the same test rows, and
4. ships the chosen model with a command-line script, `predict.py`.

## Dataset

| | |
|---|---|
| Source | [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) on Kaggle, by Atharva Ingle (version 1, December 2020) |
| Licence | Apache 2.0 (full text in [`data/LICENSE-Apache-2.0.txt`](data/LICENSE-Apache-2.0.txt)) |
| Size | 2,200 rows: 22 crops with exactly 100 rows each, no missing values, no duplicates |
| Inputs | `N`, `P`, `K` (ratio of content in the soil), `temperature` (°C), `humidity` (%), `ph`, `rainfall` (mm) |
| Target | `label`: the crop |

The CSV in `data/` is the original file, unmodified. [`data/README.md`](data/README.md) has its checksum and a download command. The dataset's own description says it was built by augmenting rainfall, climate and fertilizer data for India, so it is much cleaner than field measurements would be.

## Method

- **Exploratory analysis:** distributions, correlations, class balance and per-crop profiles (section 3 of the notebook).
- **Split:** stratified 80/20 train/test split with `random_state=42`. That gives 1,760 training rows and 440 test rows, 20 test rows per crop. The test set is used once, at the end.
- **Scaling:** `StandardScaler` sits inside every `Pipeline`, so it is fitted on the training folds only.
- **Models:** KNN (k=5), logistic regression, Gaussian Naive Bayes, SVM (RBF kernel, Platt-scaled probabilities), Random Forest (300 trees) and Hist Gradient Boosting.
- **Selection rule, fixed before looking at results:** take the highest mean 5-fold CV macro F1. Among the models within one standard deviation of it, choose the one with the lowest CV log loss, because the app shows probabilities to users.

## Results

### Model comparison

| Model | CV accuracy | CV macro F1 (mean ± SD) | CV log loss | Test accuracy | Test macro F1 |
|---|---|---|---|---|---|
| **Gaussian Naive Bayes** (chosen) | 0.9949 | 0.9949 ± 0.0042 | 0.0158 | 0.9955 | 0.9954 |
| Random Forest | 0.9932 | 0.9931 ± 0.0053 | 0.0603 | 0.9955 | 0.9955 |
| Hist Gradient Boosting | 0.9920 | 0.9921 ± 0.0042 | 0.0466 | 0.9886 | 0.9887 |
| SVM (RBF kernel) | 0.9790 | 0.9788 ± 0.0106 | 0.2285 | 0.9841 | 0.9840 |
| Logistic Regression | 0.9682 | 0.9678 ± 0.0068 | 0.2365 | 0.9727 | 0.9725 |
| KNN (k=5) | 0.9653 | 0.9650 ± 0.0124 | 0.1922 | 0.9795 | 0.9793 |

The top three models are within one standard deviation of each other in cross-validation, so the tie-break decided. Gaussian Naive Bayes has by far the lowest CV log loss. On the test set it and Random Forest each get 438 of 440 rows right.

![Macro F1 of six classifiers, cross-validation and test set](images/model_comparison.png)

### Confusion matrix

The only errors are two rice rows that the model predicted as jute. In this dataset the two crops have almost the same N, P, K and humidity ranges, and rainfall is what separates them. The two misclassified rice rows have 201 mm and 187 mm of rainfall. That is the low end of rice's range (183 to 299 mm) and right next to jute's (150 to 200 mm).

![Confusion matrix of the chosen model on the test set](images/confusion_matrix.png)

### Feature importance

Two methods agree. Permutation importance on the test set (chosen model) and impurity-based importance (Random Forest) both rank **humidity, K and rainfall** highest and **temperature and pH** lowest. Shuffling humidity lowers test macro F1 by 0.46; shuffling pH lowers it by only 0.06. AgriSense's hand-written weights give pH the largest multiplier (1.8).

![Permutation and impurity-based feature importance](images/feature_importance.png)

### Benchmark against AgriSense's hand-written model

AgriSense's `predict_crops()` is in [`baseline/agrisense_ml_model.py`](baseline/agrisense_ml_model.py), copied unchanged from `backend/core/ml_model.py`. It was scored on the 400 test rows whose crops exist in both label sets. That is 20 crops: mung bean maps to AgriSense's "Green Gram" and pigeon peas to "Pigeon Pea", while moth beans and muskmelon have no AgriSense equivalent. AgriSense's region filter was switched off because the dataset has no region column.

| Recommender | Reference data | Candidate crops | Top-1 accuracy | Top-5 accuracy |
|---|---|---|---|---|
| AgriSense as deployed | 204 hand-written rows | 60 | 14.5% | 38.2% |
| AgriSense, shared crops only | 71 hand-written rows | 20 | 25.0% | 60.5% |
| AgriSense formula + training data | 1,760 training rows | 22 | 98.0% | 100.0% |
| **Gaussian Naive Bayes** (this project) | 1,760 training rows | 22 | **99.5%** | **100.0%** |

- Removing the crops that are missing from the dataset helps (top-1 rises from 14.5% to 25.0%), but that explains only a small part of the gap.
- Keeping AgriSense's exact formula and weights but using the training rows as its reference table raises top-1 accuracy to 98.0%. The formula works. The hand-written reference values hold it back.
- Apple is an example. The dataset's apple rows have a median P of 136.5 and K of 200. AgriSense's apple rows use P from 25 to 35 and K from 90 to 110, so for those rows AgriSense most often answers "banana". For 11 of the 20 crops it never ranks the true crop first.

This does not prove that the hand-written values are agronomically wrong. The dataset is augmented, and it gives N, P and K as ratios, while AgriSense's table uses kg/ha-style values. What it does show is the practical difference: a trained model can be measured, compared and retrained when better data arrives.

### Exploratory charts

![Histograms of the seven inputs](images/feature_distributions.png)

<p>
  <img src="images/correlation_heatmap.png" width="49%" alt="Correlation heatmap of the inputs">
  <img src="images/crop_profiles.png" width="49%" alt="Per-crop median profile heatmap">
</p>

- K, P and humidity contain separate clusters that belong to one or two crops each: apple and grapes are high in K and P, and chickpea and kidney beans have low humidity.
- Only P and K are strongly correlated (r = 0.74). Without apple and grapes, that correlation drops to 0.04.
- Every crop has exactly 100 rows ([class balance chart](images/class_balance.png)).

## How to run

The project was tested with Python 3.14.6 on Windows 11.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

To re-run the whole analysis, run the command below. It rewrites `images/`, `models/` and `results/`, and takes about a minute and a half. You can also open the notebook interactively with `jupyter lab`.

```powershell
jupyter nbconvert --to notebook --execute --inplace crop_recommendation.ipynb
```

To get recommendations from the command line:

```powershell
python predict.py --N 90 --P 42 --K 43 --temperature 20.9 --humidity 82 --ph 6.5 --rainfall 203
```

```
Top 5 crops (Gaussian Naive Bayes, test accuracy 99.5%):
  1. Rice           99.5%
  2. Jute            0.5%
  3. Coffee         <0.1%
  4. Papaya         <0.1%
  5. Coconut        <0.1%
```

Options: `--top N` sets how many crops to list, `--json` gives machine-readable output, and `--model PATH` uses a different model file. If an input falls outside the range seen in training, the script prints a warning.

You can also call it from Python:

```python
>>> from predict import load_model, recommend
>>> bundle = load_model()
>>> readings = {"N": 90, "P": 42, "K": 43, "temperature": 20.9, "humidity": 82, "ph": 6.5, "rainfall": 203}
>>> [(crop, round(p, 4)) for crop, p in recommend(bundle, readings, top=3)]
[('rice', 0.9948), ('jute', 0.0052), ('coffee', 0.0)]
```

## Project structure

```
crop-recommendation-ml/
├── crop_recommendation.ipynb    EDA, model comparison, AgriSense benchmark
├── predict.py                   command-line top-5 recommendations
├── requirements.txt
├── data/
│   ├── Crop_recommendation.csv  Kaggle dataset (Apache 2.0)
│   ├── LICENSE-Apache-2.0.txt
│   └── README.md                source, checksum, download command
├── baseline/
│   └── agrisense_ml_model.py    AgriSense's hand-written recommender, unchanged
├── models/
│   └── crop_recommender.joblib  chosen pipeline plus metadata (4 KB)
├── results/                     metrics.json, model_comparison.csv, agrisense_benchmark.csv
└── images/                      charts used in this README
```

## Limitations

- The dataset is augmented and very clean. Accuracy around 99% here will not carry over to noisy field data.
- There are only 20 test rows per crop, so each per-crop score moves in steps of 5 percentage points.
- Gaussian Naive Bayes is extremely confident. In half of the test rows its second choice gets a probability below one in a hundred million. That is fine for naming the best crop. For a ranked list of options, Random Forest may suit the app better: it is just as accurate on the test set (438 of 440) and spreads its probabilities more (median second-choice probability 0.01).
- The model has no region or season input, while AgriSense has a state and zone filter.
- In this dataset N, P and K are "ratios". Soil-test readings in kg/ha need a unit check before they go into the model.

## Next steps

- **Plug the model into AgriSense.** Copy `models/crop_recommender.joblib` into `backend/core/`, add `scikit-learn==1.9.1`, `pandas` and `joblib` to AgriSense's requirements, and load the model once when Django starts. The view that calls `predict_crops()` can then call a function like this one:

  ```python
  from pathlib import Path

  import joblib
  import pandas as pd

  BUNDLE = joblib.load(Path(__file__).resolve().parent / "crop_recommender.joblib")


  def predict_crops_ml(n, p, k, ph, temp, humidity, rainfall, top=5):
      """Same argument order as predict_crops(); returns (crop, probability) pairs."""
      X = pd.DataFrame([[n, p, k, temp, humidity, ph, rainfall]], columns=BUNDLE["features"])
      proba = BUNDLE["pipeline"].predict_proba(X)[0]
      ranked = sorted(zip(BUNDLE["classes"], proba), key=lambda item: item[1], reverse=True)
      return [(crop, float(prob)) for crop, prob in ranked[:top]]
  ```

  Map the dataset labels to AgriSense's crop names first (the mapping is in section 8 of the notebook). Then `get_crop_details()` and the zone filter keep working on the ranked list.
- **Retrain on all 2,200 rows before deployment.** The saved model uses only the 1,760 training rows so that its reported test scores stay honest.
- **Test on real soil-test data,** for example Soil Health Card readings, and expect lower accuracy than on this dataset.
- **Calibrate the probabilities** with `CalibratedClassifierCV`, and compare Gaussian Naive Bayes with Random Forest for the ranked list.
- **Add region and season** as features, or keep AgriSense's zone filter on top of the model.
- **Add unit tests** for `predict.py` and a small API endpoint.

## Credits

- Author: **Umang Parmar** · [GitHub](https://github.com/Umangparmar107) · [LinkedIn](https://www.linkedin.com/in/umangparmar107/)
- Dataset: Atharva Ingle, [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset), Apache 2.0.
- Hand-written baseline: AgriSense, `backend/core/ml_model.py`.
