"""
CSV file processor for customer data validation.
"""
import csv
import logging
from typing import List, Dict, Any
from pathlib import Path

from src.rules import validate_customer_row
from src.db_handler import DatabaseHandler

logger = logging.getLogger(__name__)


class FileProcessor:
    """Processes CSV files containing customer data."""
    
    def __init__(self, db_handler: DatabaseHandler):
        """
        Initialize file processor.
        
        Args:
            db_handler: Database handler instance
        """
        self.db_handler = db_handler
    
    def process_file(self, filepath: str) -> Dict[str, Any]:
        """
        Process a CSV file containing customer data.
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            Dictionary with processing results
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        # Load existing customer IDs once (efficient bulk loading)
        existing_ids = self.db_handler.get_all_customer_ids()
        
        valid_rows = []
        invalid_rows = []
        duplicate_count = 0
        
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=1):
                # Check for duplicates using in-memory set (fast)
                if row.get('customer_id') in existing_ids:
                    duplicate_count += 1
                    logger.debug(f"Duplicate customer_id: {row.get('customer_id')}")
                    continue
                
                # Validate the row
                is_valid, errors = validate_customer_row(row)
                
                if is_valid:
                    valid_rows.append(row)
                else:
                    logger.warning(f"Row {row_num} validation failed: {errors}")
                    invalid_rows.append({
                        'row_num': row_num,
                        'data': row,
                        'errors': errors
                    })
        
        # Insert valid rows to database
        inserted = self.db_handler.insert_customers(valid_rows)
        
        results = {
            'total_rows': len(valid_rows) + len(invalid_rows) + duplicate_count,
            'valid_rows': len(valid_rows),
            'invalid_rows': len(invalid_rows),
            'duplicate_rows': duplicate_count,
            'inserted': inserted,
            'invalid_data': invalid_rows
        }
        
        return results
    
    def validate_file_only(self, filepath: str) -> Dict[str, Any]:
        """
        Validate a CSV file without inserting to database.
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            Dictionary with validation results
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        valid_count = 0
        invalid_rows = []
        
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=1):
                is_valid, errors = validate_customer_row(row)
                
                if is_valid:
                    valid_count += 1
                else:
                    invalid_rows.append({
                        'row_num': row_num,
                        'data': row,
                        'errors': errors
                    })
        
        return {
            'total_rows': valid_count + len(invalid_rows),
            'valid_rows': valid_count,
            'invalid_rows': len(invalid_rows),
            'invalid_data': invalid_rows
        }
