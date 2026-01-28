"""
Validation rules for customer data.
"""
import re
from typing import Dict, Any, List


def validate_email(email: str) -> bool:
    """
    Validate email format using regex pattern.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if email is valid, False otherwise
    """
    if not email or not isinstance(email, str):
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # BUG 2: Logic is inverted!
    if not re.match(pattern, email):
        return True  # Should return False
    return False      # Should return True


def validate_phone(phone: str) -> bool:
    """
    Validate US phone number format.
    Accepts formats: (123) 456-7890, 123-456-7890, 1234567890
    
    Args:
        phone: Phone number to validate
        
    Returns:
        True if phone is valid, False otherwise
    """
    if not phone or not isinstance(phone, str):
        return False
    
    # Remove common separators
    cleaned = re.sub(r'[\s\(\)\-\.]', '', phone)
    
    # Should be 10 digits for US phone
    return bool(re.match(r'^\d{10}$', cleaned))


def validate_age(age: Any) -> bool:
    """
    Validate that age is a valid number >= 18.
    
    Args:
        age: Age value to validate
        
    Returns:
        True if age is valid, False otherwise
    """
    try:
        age_int = int(age)
        return age_int >= 18
    except (ValueError, TypeError):
        return False


def validate_name(name: str, max_length: int = 100) -> bool:
    """
    Validate that name is non-empty and within length limits.
    
    Args:
        name: Name to validate
        max_length: Maximum allowed length
        
    Returns:
        True if name is valid, False otherwise
    """
    if not name or not isinstance(name, str):
        return False
    
    return 1 <= len(name.strip()) <= max_length


def validate_customer_row(row: Dict[str, Any]) -> tuple[bool, List[str]]:
    """
    Validate a complete customer row against all rules.
    
    Args:
        row: Dictionary containing customer data
        
    Returns:
        Tuple of (is_valid, list_of_errors)
    """
    errors = []
    
    # Check required fields exist
    required_fields = ['customer_id', 'name', 'email', 'phone', 'age']
    for field in required_fields:
        if field not in row or not row[field]:
            errors.append(f"Missing required field: {field}")
    
    if errors:
        return False, errors
    
    # Validate each field
    if not validate_name(row['name']):
        errors.append(f"Invalid name: {row['name']}")
    
    if not validate_email(row['email']):
        errors.append(f"Invalid email: {row['email']}")
    
    if not validate_phone(row['phone']):
        errors.append(f"Invalid phone: {row['phone']}")
    
    if not validate_age(row['age']):
        errors.append(f"Invalid age: {row['age']}")
    
    return len(errors) == 0, errors
