import logging
import json
import csv
import gzip
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class AppConfig:
    data_path: Path = Path("data")
    output_path: Path = Path("output")
    pedidos_path: Path = data_path / "pedidos"
    pagamentos_path: Path = data_path / "pagamentos"
    output_file: str = "relatorio_pedidos_recusados.json"
    
    def __post_init__(self):
        self.output_path.mkdir(exist_ok=True)


class DataIO:
    def __init__(self):
        pass
    
    def read_pedidos_2025(self, pedidos_path: Path) -> List[Dict[str, Any]]:
        pattern = str(pedidos_path / "pedidos-2025-*.csv.gz")
        files = list(Path(".").glob(pattern))
        
        if not files:
            raise FileNotFoundError(f"Nenhum arquivo de pedidos 2025 encontrado em {pedidos_path}")
        
        pedidos = []
        for file_path in files:
            with gzip.open(file_path, 'rt', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=';')
                for row in reader:
                    if row['DATA_CRIACAO'].startswith('2025'):
                        pedidos.append(row)
        
        return pedidos
    
    def read_pagamentos_2025(self, pagamentos_path: Path) -> List[Dict[str, Any]]:
        pattern = str(pagamentos_path / "pagamentos-2025-*.json.gz")
        files = list(Path(".").glob(pattern))
        
        if not files:
            raise FileNotFoundError(f"Nenhum arquivo de pagamentos 2025 encontrado em {pagamentos_path}")
        
        pagamentos = []
        for file_path in files:
            with gzip.open(file_path, 'rt', encoding='utf-8') as f:
                for line in f:
                    pagamentos.append(json.loads(line.strip()))
        
        return pagamentos
    
    def write_json(self, data: List[Dict[str, Any]], output_path: Path, filename: str):
        full_path = output_path / filename
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return full_path


class PedidosProcessor:
    def __init__(self):
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger(__name__)
    
    def process_pedidos_recusados(self, pedidos: List[Dict[str, Any]], pagamentos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        try:
            self.logger.info("Iniciando processamento de pedidos recusados")
            
            pedidos_processed = self._process_pedidos(pedidos)
            self.logger.info(f"Pedidos processados: {len(pedidos_processed)} registros")
            
            pagamentos_filtered = self._filter_pagamentos_recusados(pagamentos)
            self.logger.info(f"Pagamentos recusados filtrados: {len(pagamentos_filtered)} registros")
            
            result = self._join_and_finalize(pedidos_processed, pagamentos_filtered)
            self.logger.info(f"Relatório final gerado: {len(result)} registros")
            
            return result
            
        except Exception as e:
            self.logger.error(f"Erro durante o processamento: {str(e)}")
            raise
    
    def _process_pedidos(self, pedidos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        try:
            self.logger.info("Processando dados de pedidos")
            
            processed = []
            for pedido in pedidos:
                if pedido['DATA_CRIACAO'].startswith('2025'):
                    valor_total = float(pedido['VALOR_UNITARIO']) * float(pedido['QUANTIDADE'])
                    processed.append({
                        'ID_PEDIDO': pedido['ID_PEDIDO'],
                        'UF': pedido['UF'],
                        'VALOR_TOTAL': valor_total,
                        'DATA_CRIACAO': pedido['DATA_CRIACAO']
                    })
            
            return processed
                
        except Exception as e:
            self.logger.error(f"Erro no processamento de pedidos: {str(e)}")
            raise
    
    def _filter_pagamentos_recusados(self, pagamentos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        try:
            self.logger.info("Filtrando pagamentos recusados e legítimos")
            
            filtered = []
            for pagamento in pagamentos:
                if (pagamento['status'] == False and 
                    pagamento['avaliacao_fraude']['fraude'] == False):
                    filtered.append({
                        'id_pedido': pagamento['id_pedido'],
                        'forma_pagamento': pagamento['forma_pagamento']
                    })
            
            return filtered
                
        except Exception as e:
            self.logger.error(f"Erro no filtro de pagamentos: {str(e)}")
            raise
    
    def _join_and_finalize(self, pedidos: List[Dict[str, Any]], pagamentos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        try:
            self.logger.info("Realizando join e finalizando relatório")
            
            pagamentos_dict = {p['id_pedido']: p for p in pagamentos}
            result = []
            
            for pedido in pedidos:
                if pedido['ID_PEDIDO'] in pagamentos_dict:
                    pagamento = pagamentos_dict[pedido['ID_PEDIDO']]
                    result.append({
                        'id_pedido': pedido['ID_PEDIDO'],
                        'UF': pedido['UF'],
                        'forma_pagamento': pagamento['forma_pagamento'],
                        'valor_total': pedido['VALOR_TOTAL'],
                        'data_pedido': pedido['DATA_CRIACAO']
                    })
            
            result.sort(key=lambda x: (x['UF'], x['forma_pagamento'], x['data_pedido']))
            return result
                
        except Exception as e:
            self.logger.error(f"Erro no join e finalização: {str(e)}")
            raise


class PipelineOrchestrator:
    def __init__(self, data_io, business_logic, config):
        self.data_io = data_io
        self.business_logic = business_logic
        self.config = config
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        self.logger = logging.getLogger(__name__)
    
    def execute_pipeline(self) -> Path:
        try:
            self.logger.info("Iniciando execução do pipeline")
            
            self.logger.info("Lendo dados de pedidos 2025")
            pedidos = self.data_io.read_pedidos_2025(self.config.pedidos_path)
            
            self.logger.info("Lendo dados de pagamentos 2025")
            pagamentos = self.data_io.read_pagamentos_2025(self.config.pagamentos_path)
            
            self.logger.info("Processando lógica de negócio")
            result = self.business_logic.process_pedidos_recusados(pedidos, pagamentos)
            
            self.logger.info("Salvando relatório em formato JSON")
            output_path = self.data_io.write_json(
                result, 
                self.config.output_path, 
                self.config.output_file
            )
            
            self.logger.info(f"Pipeline executado com sucesso. Arquivo salvo em: {output_path}")
            return output_path
            
        except Exception as e:
            self.logger.error(f"Erro na execução do pipeline: {str(e)}")
            raise


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("Iniciando aplicação de relatório de pedidos")
        
        config = AppConfig()
        logger.info("Configuração carregada")
        
        data_io = DataIO()
        logger.info("Componente de I/O inicializado")
        
        business_logic = PedidosProcessor()
        logger.info("Lógica de negócio inicializada")
        
        orchestrator = PipelineOrchestrator(data_io, business_logic, config)
        logger.info("Orquestrador inicializado")
        
        output_path = orchestrator.execute_pipeline()
        logger.info(f"Aplicação executada com sucesso. Resultado: {output_path}")
        
    except Exception as e:
        logger.error(f"Erro na execução da aplicação: {str(e)}")
        raise


if __name__ == "__main__":
    main() 