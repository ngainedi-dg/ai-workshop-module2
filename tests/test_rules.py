"""
Unit tests for validation rules.
"""
import pytest
from src.rules import (
    validate_email,
    validate_phone,
    validate_age,
    validate_name,
    validate_customer_row
)


class TestEmailValidation:
    """Test email validation function."""
    
    def test_valid_emails(self):
        """Test that valid emails pass validation."""
        valid_emails = [
            'user@example.com',
            'test.user@email.co.uk',
            'name+tag@domain.org',
            'first.last@company.com'
        ]
        for email in valid_emails:
            assert validate_email(email), f"Should accept valid email: {email}"
    
    def test_invalid_emails(self):
        """Test that invalid emails fail validation."""
        invalid_emails = [
            'invalid-email',
            'missing@domain',
            '@nodomain.com',
            'no-at-sign.com',
            'spaces in@email.com',
            ''
        ]
        for email in invalid_emails:
            assert not validate_email(email), f"Should reject invalid email: {email}"
    
    def test_email_edge_cases(self):
        """Test edge cases for email validation."""
        assert not validate_email(None)
        assert not validate_email(123)
        assert not validate_email([])


class TestPhoneValidation:
    """Test phone validation function."""
    
    def test_valid_phones(self):
        """Test that valid US phone numbers pass validation."""
        valid_phones = [
            '5551234567',
            '555-123-4567',
            '(555) 123-4567',
            '555.123.4567'
        ]
        for phone in valid_phones:
            assert validate_phone(phone), f"Should accept valid phone: {phone}"
    
    def test_invalid_phones(self):
        """Test that invalid phone numbers fail validation."""
        invalid_phones = [
            '123',
            '12345',
            'not-a-phone',
            '555-12-3456',  # Wrong format
            ''
        ]
        for phone in invalid_phones:
            assert not validate_phone(phone), f"Should reject invalid phone: {phone}"
    
    def test_phone_edge_cases(self):
        """Test edge cases for phone validation."""
        assert not validate_phone(None)
        assert not validate_phone(123)
        assert not validate_phone([])


class TestAgeValidation:
    """Test age validation function."""
    
    def test_valid_ages(self):
        """Test that valid ages pass validation."""
        valid_ages = [18, 25, 30, 50, 100]
        for age in valid_ages:
            assert validate_age(age), f"Should accept valid age: {age}"
    
    def test_invalid_ages(self):
        """Test that invalid ages fail validation."""
        invalid_ages = [17, 0, -5, 'not-a-number', None]
        for age in invalid_ages:
            assert not validate_age(age), f"Should reject invalid age: {age}"
    
    def test_age_edge_cases(self):
        """Test edge cases for age validation."""
        assert validate_age('25')  # String that can convert to int
        assert not validate_age('25.5')  # Float string
        assert not validate_age([])


class TestNameValidation:
    """Test name validation function."""
    
    def test_valid_names(self):
        """Test that valid names pass validation."""
        valid_names = ['John', 'Mary Jane', 'O\'Brien', 'José García']
        for name in valid_names:
            assert validate_name(name), f"Should accept valid name: {name}"
    
    def test_invalid_names(self):
        """Test that invalid names fail validation."""
        invalid_names = ['', '   ', 'A' * 101]  # Empty, whitespace, too long
        for name in invalid_names:
            assert not validate_name(name), f"Should reject invalid name: {name}"
    
    def test_name_edge_cases(self):
        """Test edge cases for name validation."""
        assert not validate_name(None)
        assert not validate_name(123)
        assert validate_name('A')  # Single character
        assert validate_name('A' * 100)  # Exactly 100 chars


class TestCustomerRowValidation:
    """Test complete customer row validation."""
    
    def test_valid_customer_row(self):
        """Test that valid customer row passes validation."""
        valid_row = {
            'customer_id': 'CUST001',
            'name': 'John Smith',
            'email': 'john@example.com',
            'phone': '555-123-4567',
            'age': 35
        }
        is_valid, errors = validate_customer_row(valid_row)
        assert is_valid
        assert len(errors) == 0
    
    def test_missing_fields(self):
        """Test that missing required fields fail validation."""
        incomplete_row = {
            'customer_id': 'CUST001',
            'name': 'John Smith'
        }
        is_valid, errors = validate_customer_row(incomplete_row)
        assert not is_valid
        assert len(errors) > 0
        assert any('Missing required field' in error for error in errors)
    
    def test_invalid_email_in_row(self):
        """Test that invalid email in row fails validation."""
        invalid_row = {
            'customer_id': 'CUST001',
            'name': 'John Smith',
            'email': 'invalid-email',
            'phone': '555-123-4567',
            'age': 35
        }
        is_valid, errors = validate_customer_row(invalid_row)
        assert not is_valid
        assert any('Invalid email' in error for error in errors)
    
    def test_invalid_phone_in_row(self):
        """Test that invalid phone in row fails validation."""
        invalid_row = {
            'customer_id': 'CUST001',
            'name': 'John Smith',
            'email': 'john@example.com',
            'phone': '123',
            'age': 35
        }
        is_valid, errors = validate_customer_row(invalid_row)
        assert not is_valid
        assert any('Invalid phone' in error for error in errors)
    
    def test_underage_customer(self):
        """Test that underage customer fails validation."""
        underage_row = {
            'customer_id': 'CUST001',
            'name': 'Young Person',
            'email': 'young@example.com',
            'phone': '555-123-4567',
            'age': 15
        }
        is_valid, errors = validate_customer_row(underage_row)
        assert not is_valid
        assert any('Invalid age' in error for error in errors)
    
    def test_multiple_errors(self):
        """Test that multiple validation errors are collected."""
        bad_row = {
            'customer_id': 'CUST001',
            'name': '',
            'email': 'bad-email',
            'phone': '123',
            'age': 10
        }
        is_valid, errors = validate_customer_row(bad_row)
        assert not is_valid
        assert len(errors) >= 4  # name, email, phone, age all invalid
