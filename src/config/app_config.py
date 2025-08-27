from dataclasses import dataclass
from pathlib import Path


@dataclass
class AppConfig:
    data_path: Path = Path("data")
    output_path: Path = Path("output")
    pedidos_path: Path = data_path / "pedidos"
    pagamentos_path: Path = data_path / "pagamentos"
    output_file: str = "relatorio_pedidos_recusados.parquet"
    
    def __post_init__(self):
        self.output_path.mkdir(exist_ok=True) 