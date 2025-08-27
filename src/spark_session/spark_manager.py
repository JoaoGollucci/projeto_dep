from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, BooleanType, TimestampType


class SparkManager:
    def __init__(self, app_name: str = "RelatorioPedidos"):
        self.app_name = app_name
        self.spark = None
    
    def create_session(self) -> SparkSession:
        self.spark = SparkSession.builder \
            .appName(self.app_name) \
            .config("spark.sql.adaptive.enabled", "true") \
            .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
            .getOrCreate()
        return self.spark
    
    def get_session(self) -> SparkSession:
        if self.spark is None:
            self.create_session()
        return self.spark
    
    def stop_session(self):
        if self.spark:
            self.spark.stop()
            self.spark = None 