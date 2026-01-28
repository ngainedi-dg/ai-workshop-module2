"""
Main validator module for customer data validation service.
"""
import yaml
import logging
import sys
from pathlib import Path
from typing import Dict, Any

from src.db_handler import DatabaseHandler
from src.file_processor import FileProcessor


def load_config(filepath: str = 'config.yaml') -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    
    Args:
        filepath: Path to config file
        
    Returns:
        Configuration dictionary
    """
    if not Path(filepath).exists():
        raise FileNotFoundError(f"Config file not found: {filepath}")
    
    with open(filepath, 'r') as f:
        config = yaml.safe_load(f)
    
    # Validate required configuration keys
    required_keys = ['database', 'validation_rules', 'logging']
    missing_keys = [key for key in required_keys if key not in config]
    
    if missing_keys:
        raise ValueError(
            f"Config file missing required keys: {missing_keys}. "
            f"Please check {filepath} for typos or missing sections."
        )
    
    return config


def setup_logging(config: Dict[str, Any]):
    """
    Setup logging configuration.
    
    Args:
        config: Configuration dictionary
    """
    log_config = config.get('logging', {})
    
    # Create logs directory if it doesn't exist
    if 'file' in log_config:
        log_file = Path(log_config['file'])
        log_file.parent.mkdir(parents=True, exist_ok=True)
    
    logging.basicConfig(
        level=getattr(logging, log_config.get('level', 'INFO')),
        format=log_config.get('format', '%(asctime)s - %(levelname)s - %(message)s'),
        handlers=[
            logging.FileHandler(log_config.get('file', 'logs/validator.log')),
            logging.StreamHandler(sys.stdout)
        ]
    )


def create_validator(config_path: str = 'config.yaml') -> FileProcessor:
    """
    Create and initialize a file processor with database handler.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        Initialized FileProcessor instance
    """
    # Load configuration
    config = load_config(config_path)
    
    # Setup logging
    setup_logging(config)
    
    logger = logging.getLogger(__name__)
    logger.info("Initializing customer validator service")
    
    # Initialize database handler
    db_config = config['database']
    if db_config['type'] == 'sqlite':
        db_path = db_config.get('file', 'data/customers.db')
    else:
        raise ValueError(f"Unsupported database type: {db_config['type']}")
    
    db_handler = DatabaseHandler(db_path)
    logger.info(f"Database initialized: {db_path}")
    
    # Initialize file processor
    processor = FileProcessor(db_handler)
    logger.info("File processor ready")
    
    return processor


def main():
    """Main entry point for the validator service."""
    logger = logging.getLogger(__name__)
    
    try:
        # Initialize validator
        processor = create_validator()
        
        logger.info("Customer validation service started successfully")
        logger.info("Ready to process files")
        
        # Example usage
        # results = processor.process_file('sample_data/valid_customers.csv')
        # print(f"Processing complete: {results}")
        
    except Exception as e:
        logger.error(f"Failed to start validator service: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
