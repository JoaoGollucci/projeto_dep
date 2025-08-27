import pytest
import logging
from unittest.mock import Mock, patch


@pytest.fixture
def mock_spark():
    return Mock()


@pytest.fixture
def pedidos_processor(mock_spark):
    with patch('src.business_logic.pedidos_processor.SparkSession'):
        with patch('src.business_logic.pedidos_processor.DataFrame'):
            from src.business_logic.pedidos_processor import PedidosProcessor
            return PedidosProcessor(mock_spark)


def test_pedidos_processor_initialization(pedidos_processor, mock_spark):
    assert pedidos_processor.spark == mock_spark
    assert pedidos_processor.logger is not None


def test_pedidos_processor_has_required_methods(pedidos_processor):
    assert hasattr(pedidos_processor, 'process_pedidos_recusados')
    assert hasattr(pedidos_processor, '_process_pedidos')
    assert hasattr(pedidos_processor, '_filter_pagamentos_recusados')
    assert hasattr(pedidos_processor, '_join_and_finalize')


def test_pedidos_processor_logging_configured(pedidos_processor):
    assert pedidos_processor.logger is not None
    assert hasattr(pedidos_processor.logger, 'info')
    assert hasattr(pedidos_processor.logger, 'error')
    assert pedidos_processor.logger.name == 'src.business_logic.pedidos_processor'


def test_logging_basic_config():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger('test_logger')
    
    assert logger is not None
    assert hasattr(logger, 'info')
    assert hasattr(logger, 'error')
    assert logger.name == 'test_logger' 