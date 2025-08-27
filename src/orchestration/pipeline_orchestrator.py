from pyspark.sql import SparkSession, DataFrame
from pathlib import Path
import logging


class PipelineOrchestrator:
    def __init__(self, spark: SparkSession, data_io, business_logic, config):
        self.spark = spark
        self.data_io = data_io
        self.business_logic = business_logic
        self.config = config
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger(__name__)
    
    def execute_pipeline(self) -> Path:
        try:
            self.logger.info("Iniciando execução do pipeline")
            
            self.logger.info("Lendo dados de pedidos 2025")
            pedidos_df = self.data_io.read_pedidos_2025(self.config.pedidos_path)
            
            self.logger.info("Lendo dados de pagamentos 2025")
            pagamentos_df = self.data_io.read_pagamentos_2025(self.config.pagamentos_path)
            
            self.logger.info("Processando lógica de negócio")
            result_df = self.business_logic.process_pedidos_recusados(pedidos_df, pagamentos_df)
            
            self.logger.info("Salvando relatório em formato parquet")
            output_path = self.data_io.write_parquet(
                result_df, 
                self.config.output_path, 
                self.config.output_file
            )
            
            self.logger.info(f"Pipeline executado com sucesso. Arquivo salvo em: {output_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Erro na execução do pipeline: {str(e)}")
            raise 