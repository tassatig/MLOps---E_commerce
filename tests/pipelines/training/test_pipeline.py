"""
This is a boilerplate test file for pipeline 'training'
generated using Kedro 1.2.0.
Please add your pipeline tests here.

Kedro recommends using `pytest` framework, more info about it can be found
in the official documentation:
https://docs.pytest.org/en/latest/getting-started.html
"""

import os
import joblib
import pandas as pd
import numpy as np

model = joblib.load(os.path.expanduser("../data/06_models/model.pkl"))
X_test = pd.read_csv(os.path.expanduser("../notebooks/data/X_test.csv"))
y_test = pd.read_csv(os.path.expanduser("../notebooks/data/y_test.csv")).values.flatten()

x_unit = X_test.loc[4720, :].copy()

print("Pos : {:2.3f}%".format(model.predict_proba([x_unit])[0, 1] * 100))
x_unit_1 = X_test.loc[4720, :].copy()
x_unit_1["price"] = x_unit_1["price"] + 1
print("Pos : {:2.3f}%".format(model.predict_proba([x_unit_1])[0, 1] * 100))
x_unit_1 = X_test.loc[4720, :].copy()
x_unit_1["price"] = x_unit_1["price"] - 1
print("Pos : {:2.3f}%".format(model.predict_proba([x_unit_1])[0, 1] * 100))

X_test_price = X_test[X_test["price"] > 1]
X_test_price_plus = X_test_price.copy()
# On ne sélectionne que les articles dont le prix est > à 1€, sinon on aurait un prix ... négatif !
X_test_price_plus["price"] = X_test_price_plus["price"] + 1
X_test_price_minus = X_test_price.copy()
X_test_price_minus["price"] = X_test_price_minus["price"] - 1
y_price = pd.DataFrame()
y_price["y"] = model.predict_proba(X_test_price)[:, 1]
y_price["y+"] = model.predict_proba(X_test_price_plus)[:, 1]
y_price["y-"] = model.predict_proba(X_test_price_minus)[:, 1]
y_price["abs_delta"] = np.abs(y_price["y-"] - y_price["y+"])
y_price.sort_values("abs_delta", ascending=False).head(n=10)

idxs = list(y_price.sort_values("abs_delta", ascending=False).head(n=100).index)
X_test_price.loc[idxs, :]
