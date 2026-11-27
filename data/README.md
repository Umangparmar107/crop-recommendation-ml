# Dataset

`Crop_recommendation.csv` is the unmodified file from the Kaggle dataset [Crop Recommendation Dataset](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset) by Atharva Ingle (version 1, last updated 19 December 2020). It was downloaded on 27 November 2026 from Kaggle's public download endpoint.

- **Licence:** Apache License 2.0. The full text is in [`LICENSE-Apache-2.0.txt`](LICENSE-Apache-2.0.txt).
- **Size:** 150,034 bytes, 2,200 rows plus a header row
- **SHA-256 (as downloaded):** `54a5a6e5408668e668667efc50de2fc867c1b875e0431b4f54dd331b0a109a4e`

| Column | Meaning (from the dataset description) |
|---|---|
| `N` | ratio of nitrogen content in the soil |
| `P` | ratio of phosphorus content in the soil |
| `K` | ratio of potassium content in the soil |
| `temperature` | temperature in °C |
| `humidity` | relative humidity in % |
| `ph` | pH of the soil |
| `rainfall` | rainfall in mm |
| `label` | crop (22 classes, 100 rows each) |

To download it again:

```
curl -L -o crop-recommendation-dataset.zip https://www.kaggle.com/api/v1/datasets/download/atharvaingle/crop-recommendation-dataset
```
