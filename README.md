# Databricks Streaming Pipeline Demo

A medallion architecture streaming pipeline built with Spark Declarative Pipelines.

## Architecture

| Layer | Dataset | Type | Description |
| --- | --- | --- | --- |
| Bronze | `bronze_users` | Streaming Table | Raw ingestion from `samples.wanderbricks.users` |
| Silver | `silver_users` | Streaming Table | Cleaned data with quality expectations |
| Gold | `gold_user_summary` | Materialized View | Aggregated user counts by country and type |

## Structure

```
transformations/
├── bronze/
│   └── streaming_users.py    # Raw ingestion
├── silver/
│   └── clean_users.py        # Data cleaning & validation
└── gold/
    └── user_summary.py       # Business aggregations
utilities/
└── utils.py                  # Helper functions
```

## Data Quality

- Rows with null `user_id` or `email` are dropped at the Silver layer via `@dp.expect_or_drop`
- Emails are lowercased and trimmed for consistency
