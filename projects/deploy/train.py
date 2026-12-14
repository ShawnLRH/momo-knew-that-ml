"""Train once, save the model as NUMBERS (json). No pickle, no code in the file."""
import json
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

COLS = ["mean radius", "mean texture", "mean area", "mean smoothness"]
d = load_breast_cancer(as_frame=True)
Xtr, Xte, ytr, yte = train_test_split(d.data[COLS], d.target, random_state=0, stratify=d.target)
pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(Xtr, ytr)
sc, lr = pipe[0], pipe[1]
json.dump({"cols": COLS, "mean": sc.mean_.tolist(), "scale": sc.scale_.tolist(),
           "coef": lr.coef_[0].tolist(), "bias": float(lr.intercept_[0]),
           "limits": {c: [float(Xtr[c].min()), float(Xtr[c].max())] for c in COLS}},
          open("model.json", "w"))
print("test accuracy", round(pipe.score(Xte, yte), 3))
