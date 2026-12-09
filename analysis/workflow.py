import numpy as np
import pandas as pd
from .domain import validate


def analyze(df, *, out, plt):
    validate(df)
    out.mkdir(exist_ok=True, parents=True)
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

    plt.close("all")
