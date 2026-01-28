"""
Customer validation service package.
"""
from src.validator import create_validator, load_config
from src.file_processor import FileProcessor
from src.db_handler import DatabaseHandler
from src.rules import (
    validate_email,
    validate_phone,
    validate_age,
    validate_name,
    validate_customer_row
)

__all__ = [
    'create_validator',
    'load_config',
    'FileProcessor',
    'DatabaseHandler',
    'validate_email',
    'validate_phone',
    'validate_age',
    'validate_name',
    'validate_customer_row'
]
