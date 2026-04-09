from pyspark import pipelines as dp
from pyspark.sql.functions import col, lower, trim

@dp.expect_or_drop("valid_user_id", "user_id IS NOT NULL")
@dp.expect_or_drop("valid_email", "email IS NOT NULL")
@dp.table(
    comment="Silver: cleaned users with validated fields"
)
def silver_users():
    return (
        spark.readStream.table("bronze_users")
        .select(
            col("user_id"),
            lower(trim(col("email"))).alias("email"),
            trim(col("name")).alias("name"),
            col("country"),
            col("user_type"),
            col("is_business"),
            col("company_name"),
            col("created_at"),
            col("ingested_at"),
        )
    )
