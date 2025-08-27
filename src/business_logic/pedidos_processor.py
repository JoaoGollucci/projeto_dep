from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, when, to_timestamp, year, sum as spark_sum
import logging


class PedidosProcessor:
    def __init__(self, spark: SparkSession):
        self.spark = spark
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger(__name__)
    
    def process_pedidos_recusados(self, pedidos_df: DataFrame, pagamentos_df: DataFrame) -> DataFrame:
        try:
            self.logger.info("Iniciando processamento de pedidos recusados")
            
            pedidos_processed = self._process_pedidos(pedidos_df)
            self.logger.info(f"Pedidos processados: {pedidos_processed.count()} registros")
            
            pagamentos_filtered = self._filter_pagamentos_recusados(pagamentos_df)
            self.logger.info(f"Pagamentos recusados filtrados: {pagamentos_filtered.count()} registros")
            
            result_df = self._join_and_finalize(pedidos_processed, pagamentos_filtered)
            self.logger.info(f"Relatório final gerado: {result_df.count()} registros")
            
            return result_df
            
        except Exception as e:
            self.logger.error(f"Erro durante o processamento: {str(e)}")
            raise
    
    def _process_pedidos(self, pedidos_df: DataFrame) -> DataFrame:
        try:
            self.logger.info("Processando dados de pedidos")
            
            return pedidos_df \
                .withColumn("DATA_CRIACAO", to_timestamp(col("DATA_CRIACAO"))) \
                .withColumn("VALOR_TOTAL", col("VALOR_UNITARIO") * col("QUANTIDADE")) \
                .filter(year(col("DATA_CRIACAO")) == 2025) \
                .select(
                    col("ID_PEDIDO"),
                    col("UF"),
                    col("VALOR_TOTAL"),
                    col("DATA_CRIACAO")
                )
                
        except Exception as e:
            self.logger.error(f"Erro no processamento de pedidos: {str(e)}")
            raise
    
    def _filter_pagamentos_recusados(self, pagamentos_df: DataFrame) -> DataFrame:
        try:
            self.logger.info("Filtrando pagamentos recusados e legítimos")
            
            return pagamentos_df \
                .filter((col("status") == False) & (col("avaliacao_fraude.fraude") == False)) \
                .select(
                    col("id_pedido"),
                    col("forma_pagamento")
                )
                
        except Exception as e:
            self.logger.error(f"Erro no filtro de pagamentos: {str(e)}")
            raise
    
    def _join_and_finalize(self, pedidos_df: DataFrame, pagamentos_df: DataFrame) -> DataFrame:
        try:
            self.logger.info("Realizando join e finalizando relatório")
            
            return pedidos_df \
                .join(pagamentos_df, pedidos_df.ID_PEDIDO == pagamentos_df.id_pedido, "inner") \
                .select(
                    pedidos_df.ID_PEDIDO.alias("id_pedido"),
                    pedidos_df.UF,
                    pagamentos_df.forma_pagamento,
                    pedidos_df.VALOR_TOTAL.alias("valor_total"),
                    pedidos_df.DATA_CRIACAO.alias("data_pedido")
                ) \
                .orderBy("UF", "forma_pagamento", "data_pedido")
                
        except Exception as e:
            self.logger.error(f"Erro no join e finalização: {str(e)}")
            raise 