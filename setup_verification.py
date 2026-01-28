#!/usr/bin/env python3
"""
Setup verification script for Module 2 workshop.
Checks that all dependencies and files are correctly set up.
"""
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check Python version is 3.8+."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Check required packages are installed."""
    required = ['pytest', 'yaml', 'csv']
    missing = []
    
    for package in required:
        try:
            if package == 'yaml':
                __import__('yaml')
            else:
                __import__(package)
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} not installed")
            missing.append(package)
    
    return len(missing) == 0


def check_files():
    """Check required files exist."""
    required_files = [
        'config.yaml',
        'requirements.txt',
        'src/validator.py',
        'src/rules.py',
        'src/file_processor.py',
        'src/db_handler.py',
        'sample_data/valid_customers.csv',
        'sample_data/invalid_customers.csv',
        'tests/test_rules.py'
    ]
    
    all_exist = True
    for filepath in required_files:
        if Path(filepath).exists():
            print(f"✅ {filepath}")
        else:
            print(f"❌ {filepath} not found")
            all_exist = False
    
    return all_exist


def run_tests():
    """Run test suite to verify everything works."""
    print("\n🧪 Running tests...")
    try:
        result = subprocess.run(
            ['pytest', 'tests/', '-v'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✅ All tests passed")
            return True
        else:
            print("❌ Some tests failed")
            print(result.stdout)
            return False
    except subprocess.TimeoutExpired:
        print("❌ Tests timed out")
        return False
    except FileNotFoundError:
        print("⚠️  pytest not found - skipping tests")
        return True


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Module 2 Workshop - Setup Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Required Files", check_files),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n{name}:")
        print("-" * 40)
        results.append(check_func())
    
    # Optionally run tests
    print("\nOptional Test Run:")
    print("-" * 40)
    run_tests()
    
    print("\n" + "=" * 60)
    if all(results):
        print("✅ Setup verification complete - you're ready for the workshop!")
    else:
        print("❌ Setup incomplete - please fix the issues above")
        print("\nTo install missing dependencies, run:")
        print("  pip install -r requirements.txt")
    print("=" * 60)


if __name__ == '__main__':
    main()
