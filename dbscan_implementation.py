import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

# Load dataset
df = pd.read_csv("Mall_Customers.csv")
print(df.info())

# Encode categorical column (not used in clustering)
df['Genre'] = df['Genre'].map({'Male': 1, 'Female': 0})

# Select features for clustering
X = df[['Annual_Income_(k$)', 'Spending_Score']]

# Feature scaling (CRITICAL for DBSCAN)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply DBSCAN
dbscan = DBSCAN(eps=0.5, min_samples=5, metric='euclidean')
labels = dbscan.fit_predict(X_scaled)

# Add cluster labels to dataframe
df['Cluster'] = labels

# Print unique clusters
print("Unique cluster labels:", set(labels))

# Visualization
plt.figure(figsize=(8, 6))
plt.scatter(
    X['Annual_Income_(k$)'],
    X['Spending_Score'],
    c=labels,
    cmap='viridis',
    s=50
)
plt.title("Customer Segmentation using DBSCAN")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score")
plt.show()
