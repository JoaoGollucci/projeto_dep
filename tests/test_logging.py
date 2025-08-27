import pytest
import logging


def test_logging_configuration():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger('test_logger')
    
    assert logger is not None
    assert hasattr(logger, 'info')
    assert hasattr(logger, 'error')
    assert hasattr(logger, 'warning')
    assert hasattr(logger, 'debug')
    assert logger.name == 'test_logger'


def test_logging_levels():
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger('test_levels')
    
    assert logger is not None
    assert logger.level == 0  # NOTSET, but handler will have INFO level


def test_logging_format():
    format_string = '%(asctime)s - %(levelname)s - %(message)s'
    logging.basicConfig(level=logging.INFO, format=format_string)
    logger = logging.getLogger('test_format')
    
    assert logger is not None
    assert hasattr(logger, 'info')


def test_logging_error_handling():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger('test_error')
    
    try:
        logger.error("Test error message")
        assert True
    except Exception as e:
        pytest.fail(f"Logging error failed: {e}")


def test_logging_info_handling():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger('test_info')
    
    try:
        logger.info("Test info message")
        assert True
    except Exception as e:
        pytest.fail(f"Logging info failed: {e}") 