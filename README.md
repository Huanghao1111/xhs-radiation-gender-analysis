# Gender, Occupational Radiation, and Career Discourse

Analysis code and aggregate results for the Xiaohongshu social media study.

## Contents

- `analysis.py`: primary post-level logistic generalized estimating equation (GEE) model with author clustering, an exchangeable working correlation, and robust standard errors.
- `data/model_estimates.csv`: adjusted female-authorship effects reported in the manuscript.
- `data/role_gender_counts.csv`: practitioner role by post-level author gender.
- `data/comment_categories.csv`: aggregate counts for the retained qualitative comment sample.

## Use

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the primary model on a deidentified post-level CSV:

```bash
python analysis.py post_level.csv
```

Required columns are `author_id`, `female`, `cost`, `role`, `is_video`, `is_kol`, and `post_year_group`. The model adjusts for occupational role, video format, account-sampling source, and posting-year group.

## Data availability

Only aggregate results are distributed here. The repository contains no post text, comment text, account names, platform identifiers, profile images, or user-level records. Source data are subject to the privacy and platform restrictions described in the manuscript.
