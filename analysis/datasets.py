import numpy as np
import pandas as pd


def load(paths):
    rng = np.random.default_rng(42)

    from sklearn.datasets import make_blobs

    x, _ = make_blobs(n_samples=600, centers=10, n_features=8, random_state=42)
    df = pd.DataFrame(x)
    if paths:
        df = pd.read_csv(paths[0])

    return (df,)
