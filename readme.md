# Customer Segmentation using DBSCAN

This project applies Density-Based Spatial Clustering of Applications with Noise (DBSCAN) to customer data. It groups customers using annual income and spending score, while allowing points that do not belong to a sufficiently dense region to be labelled as noise.

## Dataset

The repository includes `Mall_Customers.csv` with customer ID, genre, age, annual income, and spending score columns. The script uses:

- `Annual_Income_(k$)`
- `Spending_Score`

`Genre` is encoded in the dataframe but is not included in the clustering features.

## Workflow

1. Load the CSV and inspect its structure.
2. Encode the `Genre` column (`Male = 1`, `Female = 0`).
3. Select annual income and spending score.
4. Standardize both features using `StandardScaler`.
5. Fit DBSCAN with `eps=0.5`, `min_samples=5`, and Euclidean distance.
6. Store the resulting labels in a `Cluster` column and print the unique labels.
7. Plot customers using the original feature values and colour points by cluster label.

DBSCAN uses `-1` for observations classified as noise.

## Technology

- Python
- pandas
- Matplotlib
- scikit-learn

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Customer_Segmentation_using_DBSCAN_Clustering.git
cd Customer_Segmentation_using_DBSCAN_Clustering

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas matplotlib scikit-learn
python dbscan_implementation.py
```

## Output

The script prints the distinct DBSCAN labels and displays a scatter plot of annual income against spending score.

## Notes

- `eps` is applied after standardization, so it is measured in scaled feature space rather than dollars or spending-score points.
- DBSCAN results can change substantially with `eps` and `min_samples`; these values should be tuned for the dataset.
- The current code does not calculate external clustering metrics or compare DBSCAN with another algorithm.
