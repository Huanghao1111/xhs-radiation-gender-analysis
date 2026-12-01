"""Fit the primary author-clustered logistic GEE model.

Input is a deidentified post-level CSV with these columns:
author_id, female, cost, role, is_video, is_kol, post_year_group

The source corpus is not distributed with this repository.
"""

from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.genmod.cov_struct import Exchangeable


def fit_primary_model(data: pd.DataFrame):
    """Return the fitted primary GEE and the adjusted female effect."""
    required = {
        "author_id", "female", "cost", "role", "is_video", "is_kol",
        "post_year_group",
    }
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    frame = data.dropna(subset=sorted(required)).copy()
    design = pd.get_dummies(
        frame[["female", "role", "is_video", "is_kol", "post_year_group"]],
        columns=["role", "post_year_group"],
        drop_first=True,
        dtype=float,
    )
    design.insert(0, "Intercept", 1.0)
    design = design.apply(pd.to_numeric, errors="raise").astype(float)

    model = sm.GEE(
        frame["cost"].astype(float),
        design,
        groups=frame["author_id"],
        family=sm.families.Binomial(),
        cov_struct=Exchangeable(),
    )
    fitted = model.fit(maxiter=300, ctol=1e-8)
    if not fitted.converged:
        raise RuntimeError("GEE did not converge")

    beta = fitted.params["female"]
    lower, upper = fitted.conf_int().loc["female"]
    effect = {
        "term": "female",
        "odds_ratio": float(np.exp(beta)),
        "ci_lower": float(np.exp(lower)),
        "ci_upper": float(np.exp(upper)),
        "p_value": float(fitted.pvalues["female"]),
        "n_posts": int(len(frame)),
        "n_authors": int(frame["author_id"].nunique()),
    }
    return fitted, effect


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Deidentified post-level CSV")
    args = parser.parse_args()
    _, effect = fit_primary_model(pd.read_csv(args.csv))
    for key, value in effect.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
