"""
Database handler for customer validation service.
"""
import sqlite3
from typing import List, Set, Optional
from pathlib import Path


class DatabaseHandler:
    """Handles all database operations for customer validation."""
    
    def __init__(self, db_path: str):
        """
        Initialize database handler.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self._ensure_db_exists()
    
    def _ensure_db_exists(self):
        """Create database and tables if they don't exist."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                age INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
    
    def get_all_customer_ids(self) -> Set[str]:
        """
        Fetch all existing customer IDs from database.
        
        Returns:
            Set of customer IDs
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM customers")
        results = cursor.fetchall()
        
        conn.close()
        
        return {row[0] for row in results}
    
    def insert_customers(self, customers: List[dict]) -> int:
        """
        Insert multiple customer records.
        
        Args:
            customers: List of customer dictionaries
            
        Returns:
            Number of customers inserted
        """
        if not customers:
            return 0
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        inserted = 0
        for customer in customers:
            try:
                cursor.execute("""
                    INSERT INTO customers (id, name, email, phone, age)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    customer['customer_id'],
                    customer['name'],
                    customer['email'],
                    customer['phone'],
                    customer['age']
                ))
                inserted += 1
            except sqlite3.IntegrityError:
                # Duplicate ID - skip
                continue
        
        conn.commit()
        conn.close()
        
        return inserted
    
    def get_customer_count(self) -> int:
        """
        Get total number of customers in database.
        
        Returns:
            Count of customers
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM customers")
        count = cursor.fetchone()[0]
        
        conn.close()
        
        return count
    
    def clear_all_customers(self):
        """Delete all customer records (for testing)."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM customers")
        
        conn.commit()
        conn.close()
