# Customer Segmentation using DBSCAN Clustering

This project applies **DBSCAN (Density-Based Spatial Clustering of Applications with Noise)** to segment mall customers based on their annual income and spending behavior.

The goal is to demonstrate density-based clustering and noise detection using an unsupervised learning approach.

---

## Objective

To identify natural customer segments and detect outliers without predefining the number of clusters.

---

## Dataset

- **File:** `Mall_Customers.csv`
- **Description:** Contains demographic and spending-related information for mall customers.

### Features Used for Clustering
- Annual_Income_(k$)
- Spending_Score

The `Genre` column is encoded but not used in clustering.

---

## Why DBSCAN?

Unlike K-Means, DBSCAN:
- Does **not require specifying the number of clusters**
- Can detect **noise and outliers**
- Works well for arbitrarily shaped clusters

---

## Workflow

1. Load and inspect dataset
2. Encode categorical values
3. Select numerical features
4. Apply feature scaling
5. Train DBSCAN clustering model
6. Visualize clusters and noise points

---

## Model Details

- **Algorithm:** DBSCAN
- **Distance Metric:** Euclidean
- **eps:** 0.5
- **min_samples:** 5
- **Preprocessing:** StandardScaler

---

## Output

- Console output showing unique cluster labels
- Scatter plot of customer segments
- Noise points labeled as `-1`

---

## How to Run

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
