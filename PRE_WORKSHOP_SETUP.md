# Pre-Workshop Setup Guide - Module 2

## Overview

Please complete these steps **before** the workshop to ensure a smooth experience. Setup should take 10-15 minutes.

---

## Step 1: Check Python Version

Open your terminal and run:

```bash
python --version
```

You need Python 3.8 or higher. If you don't have it:
- **Windows:** Download from [python.org](https://www.python.org/downloads/)
- **Mac:** `brew install python3`
- **Linux:** `sudo apt install python3.8`

---

## Step 2: Clone the Repository

```bash
git clone [REPOSITORY_URL]
cd ai-workshop-module2
```

---

## Step 3: Install Dependencies

### Option A: Using pip (Recommended)
```bash
pip install -r requirements.txt
```

### Option B: Using a virtual environment (If you prefer isolation)
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Step 4: Verify Setup

Run the setup verification script:

```bash
python setup_verification.py
```

You should see:
```
✅ Python 3.x.x
✅ pytest installed
✅ yaml installed
✅ All required files present
✅ All tests passed
```

If you see ❌ marks, follow the error messages to fix the issues.

---

## Step 5: Familiarize Yourself with the Project

### Quick tour:

```bash
# See project structure
ls -R

# Look at the bug descriptions
cat docs/BUGS.md

# Review available prompt templates
cat docs/PROMPT_TEMPLATES.md
```

### Try running the service (it will crash - that's expected!):

```bash
python -m src.validator
```

You should see an error. Don't fix it yet! We'll do that together in the workshop.

---

## Troubleshooting

### "Command not found: python"
Try `python3` instead of `python`.

### "pip: command not found"
Try `pip3` instead of `pip`, or install pip:
```bash
python -m ensurepip --upgrade
```

### "pytest not found" during verification
```bash
pip install pytest --upgrade
```

### Import errors when running tests
Make sure you're in the `ai-workshop-module2` directory:
```bash
cd ai-workshop-module2
python setup_verification.py
```

### Still having issues?
- Check that you're in the right directory
- Try using a virtual environment (Option B above)
- Post in the workshop Slack channel with your error message

---

## What to Bring to the Workshop

- ✅ Laptop with setup complete
- ✅ Text editor or IDE (VS Code, PyCharm, etc.)
- ✅ Access to Claude.ai or ChatGPT (for AI assistance)
- ✅ Notepad or the DEBUGGING_WORKFLOW_TEMPLATE.md printed

---

## Optional: Get Familiar with AI Tools

If you're new to using AI for coding, try a few practice prompts:

```
1. "Explain what this Python function does: [paste a function]"
2. "I'm getting this error: [paste error]. What does it mean?"
3. "How do I write a pytest test for [some functionality]?"
```

This will help you get comfortable with prompting during the workshop.

---

## Workshop Day Checklist

- [ ] Laptop charged
- [ ] Setup verified (ran setup_verification.py successfully)
- [ ] AI tool (Claude.ai/ChatGPT) account ready
- [ ] Text editor open
- [ ] Slack channel open for prompt sharing
- [ ] Debugging workflow template ready

---

## Questions?

Post in the workshop Slack channel or email [YOUR_EMAIL].

**See you at the workshop!** 🚀
