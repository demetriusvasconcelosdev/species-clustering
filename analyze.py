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
