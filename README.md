# Relatório de Pedidos de Venda

Este projeto PySpark gera um relatório de pedidos de venda cujos pagamentos foram recusados (status=false) e que na avaliação de fraude foram classificados como legítimos (fraude=false).

## Funcionalidades

- Processamento de dados de pedidos e pagamentos de 2025
- Filtragem de pagamentos recusados e legítimos
- Geração de relatório em formato Parquet
- Ordenação por UF, forma de pagamento e data do pedido

## Estrutura do Projeto

```
projeto_dep/
├── src/
│   ├── config/           # Configurações centralizadas
│   ├── spark_session/    # Gerenciamento da sessão Spark
│   ├── io/              # Leitura e escrita de dados
│   ├── business_logic/  # Lógica de negócios
│   └── orchestration/   # Orquestração do pipeline
├── tests/               # Testes unitários
├── data/                # Dados de entrada
├── output/              # Dados de saída
├── main.py              # Ponto de entrada da aplicação
├── requirements.txt     # Dependências
├── pyproject.toml       # Configuração do projeto
└── README.md           # Documentação
```

## Instalação

1. Clone o repositório
2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Execução

Para executar o pipeline completo:

```bash
python main.py
```

## Testes

Para executar os testes unitários:

```bash
pytest tests/
```

## Arquitetura

O projeto segue os princípios de:
- Orientação a objetos
- Injeção de dependências
- Schemas explícitos
- Configurações centralizadas
- Logging estruturado
- Tratamento de erros

## Saída

O relatório é gerado em formato Parquet contendo:
- ID do pedido
- Estado (UF)
- Forma de pagamento
- Valor total do pedido
- Data do pedido 