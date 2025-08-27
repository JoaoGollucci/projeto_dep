import pytest
from unittest.mock import Mock, MagicMock
from src.business_logic.pedidos_processor import PedidosProcessor


@pytest.fixture
def mock_spark():
    return Mock()


@pytest.fixture
def pedidos_processor(mock_spark):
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