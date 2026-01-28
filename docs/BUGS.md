# Known Issues - Customer Validation Service

## Overview

The customer validation service has several bugs that need to be fixed. These bugs were reported by different teams and have different priorities.

---

## Bug 1: Service Won't Start 🔴

**Priority:** Critical  
**Reported by:** Operations team  
**Status:** Blocking all other work

### Description
The validation service crashes immediately on startup with a KeyError. The service cannot be used until this is fixed.

### How to Reproduce
```bash
python -m src.validator
```

### Expected Behavior
Service should start successfully and log "Customer validation service started successfully"

### Actual Behavior
Service crashes with:
```
KeyError: 'database'
```

### Your Task
1. Run the service and capture the full error message
2. Use AI to understand what the error means
3. Find and fix the configuration issue
4. Add defensive code to prevent similar errors in the future

### Time Estimate
15 minutes (guided exercise)

---

## Bug 2: Email Validation is Broken 🟠

**Priority:** High  
**Reported by:** Data quality team  
**Status:** Causing data quality issues

### Description
The email validation logic appears to be backwards. Valid customer emails are being rejected, and some invalid emails are passing validation. This is causing legitimate customers to be filtered out.

### How to Reproduce
```bash
pytest tests/test_rules.py::TestEmailValidation -v
```

### Expected Behavior
- Valid emails like `user@example.com` should return `True`
- Invalid emails like `invalid-email` should return `False`

### Actual Behavior
- Valid emails return `False`
- Invalid emails return `True`
- Tests are failing

### Additional Context
The data quality team also mentioned that when validation fails, they're still seeing invalid data in the database. There might be a second issue where validation errors are not properly handled.

### Your Task
1. Run the tests to see which ones are failing
2. Find the logic error in `src/rules.py`
3. Fix the inverted validation logic
4. Find and fix the "silent failure" issue where invalid data gets through
5. Verify all tests pass

### Time Estimate
25-30 minutes (independent work)

---

## Bug 3: Slow File Processing 🟡

**Priority:** Medium  
**Reported by:** Customer support  
**Status:** Causing delays and complaints

### Description
Processing large customer files takes way too long. A file with 10,000 rows is taking 45+ seconds to process. This should complete in under 5 seconds.

### How to Reproduce
```python
from src.validator import create_validator

processor = create_validator()
import time

start = time.time()
results = processor.process_file('sample_data/large_dataset.csv')
elapsed = time.time() - start

print(f"Processed {results['total_rows']} rows in {elapsed:.2f} seconds")
```

### Expected Behavior
10,000 rows should process in < 5 seconds

### Actual Behavior
10,000 rows takes 45+ seconds

### Your Task
1. Run the performance test above
2. Use AI to understand what the `process_file()` function does
3. Identify the performance bottleneck (hint: database queries)
4. Fix the N+1 query problem
5. Verify processing time improves to < 5 seconds
6. **Bonus:** Find the security vulnerability in the duplicate checking code

### Time Estimate
25-30 minutes (independent work)

---

## Tips for Success

### General Debugging Approach
1. **Understand** - What's wrong? What should happen?
2. **Diagnose** - What's the root cause?
3. **Fix** - Apply minimal, targeted change
4. **Prevent** - Add tests, logging, validation

### Using AI Effectively
- Paste complete error messages
- Show the relevant code
- Ask for explanations in plain language
- Request defensive code patterns
- Check the PROMPT_TEMPLATES.md for ready-to-use prompts

### Getting Unstuck
- Read the hints in each bug description
- Check the Debugging Workflow Template
- Share your prompts in Slack - learn from others
- Ask for help if you're stuck for >10 minutes

---

## After Fixing All Bugs

Once you've fixed all three bugs:
1. Run the full test suite: `pytest tests/ -v`
2. Process the large dataset and verify performance
3. Check the SOLUTION_GUIDE.md to compare your approach
4. Share your debugging strategies with the team

Good luck debugging! 🐛🔍
