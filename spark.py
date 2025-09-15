from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, window
from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from config import KAFKA_BOOTSTRAP, KAFKA_TOPIC, DATA_PATH, CHECKPOINT_PATH

spark = (
    SparkSession.builder
    .appName("SatelliteDataProcessing")
    # Reasonable local dev configs; in production tune accordingly
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)

# Define schema for incoming JSON satellite data
schema = StructType([
    StructField("timestamp", DoubleType(), True),
    StructField("satellite_id", StringType(), True),
    StructField("latitude", DoubleType(), True),
    StructField("longitude", DoubleType(), True),
    StructField("temperature", DoubleType(), True),
    StructField("radiation_level", DoubleType(), True)
])

# Read from Kafka
df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP) \
    .option("subscribe", KAFKA_TOPIC) \
    .option("startingOffsets", "latest") \
    .load()

# Parse JSON data from the Kafka 'value' field
parsed_df = df.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

# Watermark for late data tolerance and simple filter
filtered_df = parsed_df \
    .withWatermark("timestamp", "1 minute") \
    .filter((col("temperature") > -40) & (col("temperature") < 45))

# Partitioned sink to optimize listing and downstream queries
writer = (
    filtered_df.writeStream
    .format("parquet")
    .option("path", DATA_PATH)
    .option("checkpointLocation", CHECKPOINT_PATH)
    .partitionBy("satellite_id")
    .outputMode("append")
)

query = writer.start()
query.awaitTermination()
