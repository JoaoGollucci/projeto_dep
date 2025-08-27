import pytest
import logging


def test_logging_configuration():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger(__name__)
    
    assert logger.level == 0  # NOTSET, but the handler will have INFO level
    assert logger.name == 'tests.test_basic'


def test_basic_imports():
    try:
        import sys
        import os
        import pathlib
        assert True
    except ImportError as e:
        pytest.fail(f"Failed to import basic modules: {e}")


def test_project_structure():
    import os
    
    required_dirs = [
        'src',
        'src/config',
        'src/spark_session', 
        'src/io',
        'src/business_logic',
        'src/orchestration',
        'tests'
    ]
    
    for dir_path in required_dirs:
        assert os.path.exists(dir_path), f"Directory {dir_path} does not exist"


def test_required_files():
    import os
    
    required_files = [
        'main.py',
        'requirements.txt',
        'pyproject.toml',
        'README.md',
        'MANIFEST.in',
        'src/config/app_config.py',
        'src/spark_session/spark_manager.py',
        'src/io/data_io.py',
        'src/business_logic/pedidos_processor.py',
        'src/orchestration/pipeline_orchestrator.py'
    ]
    
    for file_path in required_files:
        assert os.path.exists(file_path), f"File {file_path} does not exist" 