from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
out = Path("output")
out.mkdir(exist_ok=True)
from sklearn.datasets import make_blobs

x, _ = make_blobs(n_samples=600, centers=10, n_features=8, random_state=42)
df = pd.DataFrame(x)
if len(sys.argv) > 1:
    df = pd.read_csv(sys.argv[1])
df.describe(include="all").to_csv(out / "summary.csv")
from sklearn.preprocessing import StandardScaler

features = df.drop(
    columns=["cell_type", "target_class", "price", "species"], errors="ignore"
)
features = pd.get_dummies(features).astype(float)
z = StandardScaler().fit_transform(features.fillna(features.median()))
from scipy.cluster.hierarchy import linkage, dendrogram, cut_tree

tree = linkage(z, method="ward")
df["cluster"] = cut_tree(tree, n_clusters=10).ravel()
dendrogram(tree, truncate_mode="lastp", p=20)
print(df.groupby("cluster").mean(numeric_only=True))
df.to_csv(out / "results.csv", index=False)
plt.savefig(out / "chart.png", bbox_inches="tight")
