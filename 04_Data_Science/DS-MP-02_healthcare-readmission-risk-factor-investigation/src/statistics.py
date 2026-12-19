import numpy as np
import pandas as pd
from scipy.stats import binomtest, fisher_exact
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict


def calculate_readmission_rate(df, group_cols=None):
    """Wilson 95% intervals with suppression below 20 observed people."""
    groups = df.groupby(group_cols, observed=True) if group_cols else [(("All",), df)]
    rows = []
    for key, part in groups:
        y = part.readmitted_30d.dropna()
        n = len(y)
        row = dict(
            zip(group_cols or ["population"], key if isinstance(key, tuple) else [key])
        )
        row["suppressed"] = n < 20
        if n >= 20:
            count = int(y.sum())
            ci = binomtest(count, n).proportion_ci(method="wilson")
            row.update(events=count, n=n, rate=count / n, low=ci.low, high=ci.high)
        rows.append(row)
    return pd.DataFrame(rows)


def compare_risk_factors(df, factor_cols):
    """Compare each reported level with the first visible level using Fisher tests."""
    frames = []
    for factor in factor_cols:
        rates = calculate_readmission_rate(df, [factor]).rename(
            columns={factor: "level"}
        )
        rates["factor"] = factor
        visible = rates[~rates.suppressed]
        if len(visible):
            ref = visible.iloc[0]
            for idx, row in visible.iloc[1:].iterrows():
                test = fisher_exact(
                    [[row.events, row.n - row.events], [ref.events, ref.n - ref.events]]
                )
                rates.loc[idx, ["reference", "difference", "p_fisher"]] = [
                    ref.level,
                    row.rate - ref.rate,
                    test.pvalue,
                ]
        frames.append(rates)
    return pd.concat(frames, ignore_index=True)


def build_adjusted_association_model(df):
    """Exploratory adjusted odds ratios with person bootstrap and OOF diagnostics."""
    data = df.dropna(subset=["comorbidity_count"])
    x = pd.get_dummies(
        data[
            [
                "age_band",
                "discharge_disposition",
                "length_of_stay_days",
                "prior_admissions_12m",
                "comorbidity_count",
            ]
        ],
        drop_first=True,
        dtype=float,
    )
    y = data.readmitted_30d
    if (
        y.value_counts().min() < 5
        or y.nunique() != 2
        or data.patient_key.duplicated().any()
    ):
        raise ValueError("Need distinct people and five observations of each outcome")
    model = LogisticRegression(C=1, max_iter=1000)
    folds = StratifiedKFold(5, shuffle=True, random_state=9)
    pred = cross_val_predict(model, x, y, cv=folds, method="predict_proba")[:, 1]
    baseline = cross_val_predict_mean(y, folds)
    rng = np.random.default_rng(9)
    samples = []
    for _ in range(200):
        ids = rng.integers(len(y), size=len(y))
        if y.iloc[ids].nunique() == 2:
            samples.append(model.fit(x.iloc[ids], y.iloc[ids]).coef_[0])
    low, high = np.exp(np.percentile(samples, [2.5, 97.5], axis=0))
    return pd.DataFrame(
        dict(
            term=x.columns,
            n=len(data),
            odds_ratio=np.exp(model.fit(x, y).coef_[0]),
            low=low,
            high=high,
            brier=np.mean((y - pred) ** 2),
            baseline=np.mean((y - baseline) ** 2),
            condition=np.linalg.cond((x - x.mean()) / x.std()),
        )
    )


def cross_val_predict_mean(y, folds):
    """Predict held-out outcomes with each training fold's prevalence."""
    out = np.zeros(len(y))
    for train, test in folds.split(y, y):
        out[test] = y.iloc[train].mean()
    return out
