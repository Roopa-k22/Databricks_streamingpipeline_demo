from pyspark import pipelines as dp
from pyspark.sql.functions import col, count, countDistinct

@dp.materialized_view(
    comment="Gold: user counts aggregated by country and user type"
)
def gold_user_summary():
    return (
        spark.read.table("silver_users")
        .groupBy("country", "user_type")
        .agg(
            count("user_id").alias("total_users"),
            countDistinct("company_name").alias("distinct_companies"),
        )
    )
