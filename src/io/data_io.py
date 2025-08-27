from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, BooleanType, TimestampType
from pathlib import Path
import glob


class DataIO:
    def __init__(self, spark: SparkSession):
        self.spark = spark
        self.pedidos_schema = StructType([
            StructField("ID_PEDIDO", StringType(), False),
            StructField("PRODUTO", StringType(), True),
            StructField("VALOR_UNITARIO", DoubleType(), True),
            StructField("QUANTIDADE", DoubleType(), True),
            StructField("DATA_CRIACAO", StringType(), True),
            StructField("UF", StringType(), True),
            StructField("ID_CLIENTE", StringType(), True)
        ])
        
        self.pagamentos_schema = StructType([
            StructField("id_pedido", StringType(), False),
            StructField("forma_pagamento", StringType(), True),
            StructField("valor_pagamento", DoubleType(), True),
            StructField("status", BooleanType(), True),
            StructField("data_processamento", StringType(), True),
            StructField("avaliacao_fraude", StructType([
                StructField("fraude", BooleanType(), True),
                StructField("score", DoubleType(), True)
            ]), True)
        ])
    
    def read_pedidos_2025(self, pedidos_path: Path) -> DataFrame:
        pattern = str(pedidos_path / "pedidos-2025-*.csv.gz")
        files = glob.glob(pattern)
        
        if not files:
            raise FileNotFoundError(f"Nenhum arquivo de pedidos 2025 encontrado em {pedidos_path}")
        
        df = self.spark.read \
            .option("header", "true") \
            .option("delimiter", ";") \
            .option("compression", "gzip") \
            .schema(self.pedidos_schema) \
            .csv(files)
        
        return df
    
    def read_pagamentos_2025(self, pagamentos_path: Path) -> DataFrame:
        pattern = str(pagamentos_path / "pagamentos-2025-*.json.gz")
        files = glob.glob(pattern)
        
        if not files:
            raise FileNotFoundError(f"Nenhum arquivo de pagamentos 2025 encontrado em {pagamentos_path}")
        
        df = self.spark.read \
            .option("compression", "gzip") \
            .schema(self.pagamentos_schema) \
            .json(files)
        
        return df
    
    def write_parquet(self, df: DataFrame, output_path: Path, filename: str):
        full_path = output_path / filename
        df.write.mode("overwrite").parquet(str(full_path))
        return full_path 