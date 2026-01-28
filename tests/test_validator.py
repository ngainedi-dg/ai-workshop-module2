"""
Unit tests for main validator module.
"""
import pytest
import tempfile
import yaml
from pathlib import Path

from src.validator import load_config, create_validator


@pytest.fixture
def valid_config_file():
    """Create a temporary valid config file."""
    config_data = {
        'database': {
            'host': 'localhost',
            'port': 5432,
            'name': 'test_db',
            'type': 'sqlite',
            'file': 'data/test.db'
        },
        'validation_rules': {
            'email_required': True,
            'phone_format': 'US'
        },
        'logging': {
            'level': 'INFO',
            'file': 'logs/test.log',
            'format': '%(asctime)s - %(levelname)s - %(message)s'
        }
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(config_data, f)
        filepath = f.name
    
    yield filepath
    Path(filepath).unlink(missing_ok=True)


@pytest.fixture
def invalid_config_file():
    """Create a temporary invalid config file (missing keys)."""
    config_data = {
        'database': {
            'host': 'localhost'
        }
        # Missing validation_rules and logging
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
        yaml.dump(config_data, f)
        filepath = f.name
    
    yield filepath
    Path(filepath).unlink(missing_ok=True)


class TestConfigLoading:
    """Test configuration loading functionality."""
    
    def test_load_valid_config(self, valid_config_file):
        """Test loading a valid config file."""
        config = load_config(valid_config_file)
        
        assert 'database' in config
        assert 'validation_rules' in config
        assert 'logging' in config
        assert config['database']['type'] == 'sqlite'
    
    def test_load_missing_config(self):
        """Test that missing config file raises error."""
        with pytest.raises(FileNotFoundError):
            load_config('nonexistent.yaml')
    
    def test_load_invalid_config(self, invalid_config_file):
        """Test that config with missing keys raises error."""
        with pytest.raises(ValueError) as exc_info:
            load_config(invalid_config_file)
        
        assert 'missing required keys' in str(exc_info.value)
        assert 'validation_rules' in str(exc_info.value)
        assert 'logging' in str(exc_info.value)


class TestValidatorCreation:
    """Test validator service creation."""
    
    def test_create_validator(self, valid_config_file):
        """Test creating a validator service."""
        processor = create_validator(valid_config_file)
        
        assert processor is not None
        assert hasattr(processor, 'process_file')
        assert hasattr(processor, 'validate_file_only')
    
    def test_create_validator_with_invalid_config(self, invalid_config_file):
        """Test that invalid config prevents validator creation."""
        with pytest.raises(ValueError):
            create_validator(invalid_config_file)
