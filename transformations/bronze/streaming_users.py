from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp

@dp.table(
    comment="Bronze: raw users ingested as a streaming table"
)
def bronze_users():
    return (
        spark.readStream.table("samples.wanderbricks.users")
        .withColumn("ingested_at", current_timestamp())
    )
