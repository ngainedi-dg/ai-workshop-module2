"""
Unit tests for file processor.
"""
import pytest
import tempfile
import csv
from pathlib import Path

from src.file_processor import FileProcessor
from src.db_handler import DatabaseHandler


@pytest.fixture
def temp_db():
    """Create a temporary database for testing."""
    with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as f:
        db_path = f.name
    
    db_handler = DatabaseHandler(db_path)
    yield db_handler
    
    # Cleanup
    Path(db_path).unlink(missing_ok=True)


@pytest.fixture
def processor(temp_db):
    """Create a file processor with temporary database."""
    return FileProcessor(temp_db)


@pytest.fixture
def valid_csv_file():
    """Create a temporary CSV file with valid data."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['customer_id', 'name', 'email', 'phone', 'age'])
        writer.writeheader()
        writer.writerow({
            'customer_id': 'TEST001',
            'name': 'Test User',
            'email': 'test@example.com',
            'phone': '555-123-4567',
            'age': 30
        })
        writer.writerow({
            'customer_id': 'TEST002',
            'name': 'Another User',
            'email': 'another@example.com',
            'phone': '555-234-5678',
            'age': 25
        })
        filepath = f.name
    
    yield filepath
    Path(filepath).unlink(missing_ok=True)


@pytest.fixture
def invalid_csv_file():
    """Create a temporary CSV file with invalid data."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['customer_id', 'name', 'email', 'phone', 'age'])
        writer.writeheader()
        writer.writerow({
            'customer_id': 'BAD001',
            'name': 'Bad Email',
            'email': 'invalid-email',
            'phone': '555-123-4567',
            'age': 30
        })
        writer.writerow({
            'customer_id': 'BAD002',
            'name': 'Underage',
            'email': 'underage@example.com',
            'phone': '555-234-5678',
            'age': 15
        })
        filepath = f.name
    
    yield filepath
    Path(filepath).unlink(missing_ok=True)


class TestFileProcessor:
    """Test file processor functionality."""
    
    def test_process_valid_file(self, processor, valid_csv_file):
        """Test processing a file with all valid data."""
        results = processor.process_file(valid_csv_file)
        
        assert results['total_rows'] == 2
        assert results['valid_rows'] == 2
        assert results['invalid_rows'] == 0
        assert results['inserted'] == 2
    
    def test_process_invalid_file(self, processor, invalid_csv_file):
        """Test processing a file with invalid data."""
        results = processor.process_file(invalid_csv_file)
        
        assert results['total_rows'] == 2
        assert results['valid_rows'] == 0
        assert results['invalid_rows'] == 2
        assert results['inserted'] == 0
    
    def test_duplicate_detection(self, processor, valid_csv_file):
        """Test that duplicate customers are detected."""
        # Process file first time
        results1 = processor.process_file(valid_csv_file)
        assert results1['inserted'] == 2
        
        # Process same file again - should detect duplicates
        results2 = processor.process_file(valid_csv_file)
        assert results2['duplicate_rows'] == 2
        assert results2['inserted'] == 0
    
    def test_file_not_found(self, processor):
        """Test that missing file raises error."""
        with pytest.raises(FileNotFoundError):
            processor.process_file('nonexistent.csv')
    
    def test_validate_only(self, processor, valid_csv_file):
        """Test validation without database insertion."""
        results = processor.validate_file_only(valid_csv_file)
        
        assert results['total_rows'] == 2
        assert results['valid_rows'] == 2
        assert results['invalid_rows'] == 0
        
        # Verify nothing was inserted to database
        assert processor.db_handler.get_customer_count() == 0


class TestFileProcessorPerformance:
    """Test file processor performance with large files."""
    
    def test_large_file_performance(self, processor):
        """Test that large file processing is efficient."""
        # This test would use the large_dataset.csv file
        # In a real scenario, we'd measure execution time
        # For now, we'll just verify it completes
        
        large_file = 'sample_data/large_dataset.csv'
        if Path(large_file).exists():
            import time
            start = time.time()
            results = processor.process_file(large_file)
            elapsed = time.time() - start
            
            # Should process 10K rows in reasonable time (<5 seconds)
            assert elapsed < 5.0, f"Processing took {elapsed:.2f}s, should be <5s"
            assert results['total_rows'] == 10000
        else:
            pytest.skip("Large dataset file not found")
