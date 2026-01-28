# Module 2: Debugging, Recovery & Code Understanding

## Workshop Overview

**Duration:** 2 hours  
**Focus:** AI-Assisted Debugging Workflow

In this module, you'll learn how to systematically debug and fix code issues using AI assistance. You've inherited a customer data validation service with several bugs - your job is to find and fix them!

## The Scenario

You've inherited a data validation service from a developer who left suddenly. The service is supposed to validate customer CSV files before loading them into a database, but there are issues:

- ❌ The service won't start (config error)
- ❌ Validation logic is broken (tests failing)
- ❌ Performance is terrible (45 seconds for 10K rows)

Your mission: Fix these bugs using the **Understand → Diagnose → Fix → Prevent** workflow.

## Pre-Workshop Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ai-workshop-module2
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Verify Setup

```bash
python setup_verification.py
```

You should see all checks pass ✅

## The Three Bugs

### Bug 1: Startup Crash [Guided Exercise - 15 min]
**Priority:** Critical  
**Symptom:** Service crashes immediately with a KeyError

**Your task:**
1. Try to run the service: `python -m src.validator`
2. Use AI to understand the error
3. Find and fix the configuration issue
4. Add defensive code to prevent similar errors

### Bug 2: Logic Error [Independent - 30 min]
**Priority:** High  
**Symptom:** Email validation is backwards - valid emails rejected, invalid emails accepted

**Your task:**
1. Run tests: `pytest tests/test_validator.py -v`
2. Find the inverted logic in `src/rules.py`
3. Fix the validation function
4. Find and fix the silent failure issue

### Bug 3: Performance Issue [Independent - 30 min]
**Priority:** Medium  
**Symptom:** Processing large files takes 45+ seconds

**Your task:**
1. Process the large file: See how slow it is
2. Use AI to understand the code and find the bottleneck
3. Fix the N+1 query problem
4. Verify performance improves to <5 seconds

## The AI-Assisted Debugging Workflow

```
Understand → What's wrong? What should happen?
    ↓
Diagnose → What's the root cause? Generate hypotheses.
    ↓
Fix → Apply minimal, targeted change.
    ↓
Prevent → Add tests, logging, validation.
```

## Project Structure

```
ai-workshop-module2/
├── config.yaml              # Configuration (has a bug!)
├── requirements.txt
├── setup_verification.py
│
├── src/
│   ├── validator.py        # Main entry point
│   ├── rules.py            # Validation rules (has logic bug!)
│   ├── file_processor.py   # CSV processing (has performance bug!)
│   └── db_handler.py       # Database operations
│
├── tests/
│   ├── test_rules.py       # Unit tests
│   ├── test_validator.py
│   └── test_file_processor.py
│
└── sample_data/
    ├── valid_customers.csv
    ├── invalid_customers.csv
    └── large_dataset.csv   # 10,000 rows for performance testing
```

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_rules.py -v

# Run tests with coverage
pytest tests/ --cov=src
```

## Working with the Database

The service uses SQLite by default. Database file will be created at `data/customers.db`.

```python
from src.validator import create_validator

# Create validator instance
processor = create_validator()

# Process a file
results = processor.process_file('sample_data/valid_customers.csv')
print(results)
```

## Tips for Success

1. **Use the Debugging Workflow Template** - Fill it in for each bug
2. **Paste your prompts in Slack** - Learn from others' approaches
3. **Read error messages carefully** - They contain valuable clues
4. **Check the Prompt Templates** - 12 ready-to-use debugging prompts
5. **Verify your fixes** - Run tests after each change

## Resources

- **PROMPT_TEMPLATES.md** - Reusable AI prompts for debugging
- **BUGS.md** - Detailed bug descriptions
- **SOLUTION_GUIDE.md** - Available after the workshop

## After the Workshop

Once you've completed the exercises, you can:
- Review the solution branch for complete fixes
- Share your debugging strategies with the team
- Apply the workflow to real bugs in your projects
- Add the Prompt Templates to your daily workflow

## Questions?

If you get stuck during setup:
1. Check the setup_verification.py output
2. Make sure all dependencies are installed
3. Verify Python version is 3.8+
4. Ask for help in the workshop Slack channel

---

**Ready to debug?** Start with Bug 1 - we'll do that one together! 🐛🔍
