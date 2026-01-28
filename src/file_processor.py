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
    
    def check_duplicate_in_db(self, customer_id: str) -> bool:
        """
        Check if customer ID already exists in database.
        
        BUG 3: This method makes individual database queries - N+1 problem!
        Also has SQL injection vulnerability.
        
        Args:
            customer_id: Customer ID to check
            
        Returns:
            True if customer exists, False otherwise
        """
        import sqlite3
        conn = sqlite3.connect(self.db_handler.db_path)
        cursor = conn.cursor()
        
        # SQL INJECTION VULNERABILITY: Using string formatting
        query = f"SELECT COUNT(*) FROM customers WHERE id = '{customer_id}'"
        cursor.execute(query)
        result = cursor.fetchone()
        
        conn.close()
        
        return result[0] > 0
    
    def process_file(self, filepath: str) -> Dict[str, Any]:
        """
        Process a CSV file containing customer data.
        
        BUG 3: Calls check_duplicate_in_db() for EVERY row - N+1 query problem!
        For 10,000 rows, this makes 10,000 individual database queries.
        
        Args:
            filepath: Path to CSV file
            
        Returns:
            Dictionary with processing results
        """
        if not Path(filepath).exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        valid_rows = []
        invalid_rows = []
        duplicate_count = 0
        
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=1):
                # BUG 3: Database query inside loop - VERY SLOW!
                if self.check_duplicate_in_db(row.get('customer_id', '')):
                    duplicate_count += 1
                    logger.debug(f"Duplicate customer_id: {row.get('customer_id')}")
                    continue
                
                # Validate the row
                is_valid, errors = validate_customer_row(row)
                
                if is_valid:
                    valid_rows.append(row)
                else:
                    # BUG 2 (SILENT FAILURE): Only logs warning but continues processing!
                    # Invalid data still gets through
                    logger.warning(f"Row {row_num} validation failed: {errors}")
                    invalid_rows.append({
                        'row_num': row_num,
                        'data': row,
                        'errors': errors
                    })
                    # Missing: continue or skip - invalid data gets added!
        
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
