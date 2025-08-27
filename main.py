from src.config.app_config import AppConfig
from src.spark_session.spark_manager import SparkManager
from src.io.data_io import DataIO
from src.business_logic.pedidos_processor import PedidosProcessor
from src.orchestration.pipeline_orchestrator import PipelineOrchestrator
import logging


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("Iniciando aplicação de relatório de pedidos")
        
        config = AppConfig()
        logger.info("Configuração carregada")
        
        spark_manager = SparkManager()
        spark = spark_manager.create_session()
        logger.info("Sessão Spark criada")
        
        data_io = DataIO(spark)
        logger.info("Componente de I/O inicializado")
        
        business_logic = PedidosProcessor(spark)
        logger.info("Lógica de negócio inicializada")
        
        orchestrator = PipelineOrchestrator(spark, data_io, business_logic, config)
        logger.info("Orquestrador inicializado")
        
        output_path = orchestrator.execute_pipeline()
        logger.info(f"Aplicação executada com sucesso. Resultado: {output_path}")
        
    except Exception as e:
        logger.error(f"Erro na execução da aplicação: {str(e)}")
        raise
    finally:
        if 'spark_manager' in locals():
            spark_manager.stop_session()
            logger.info("Sessão Spark finalizada")


if __name__ == "__main__":
    main() 