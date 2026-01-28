# AI-Assisted Debugging Prompt Templates

## Overview

This document contains 12 reusable prompt templates for common debugging scenarios. Copy these templates and fill in your specific details when debugging.

---

## Category 1: Error Interpretation

### Template 1.1: Understanding Stack Traces
```
I'm getting this error when running my code:

[paste full error message and stack trace]

Can you explain what's happening in plain language? What are the most likely causes?
```

**When to use:** Any error with a stack trace  
**What you'll get:** Plain language explanation + possible causes

---

### Template 1.2: Configuration Errors
```
My application won't start. Here's the error:

[paste error]

Here's my configuration file:

[paste config.yaml or .env]

What's wrong with my configuration?
```

**When to use:** Startup errors, config issues  
**What you'll get:** Specific config problems identified

---

## Category 2: Root Cause Diagnosis

### Template 2.1: Test-Driven Debugging
```
This test is failing:

[paste test code]

Here's the function being tested:

[paste function]

What's wrong with the code? Why is the test failing?
```

**When to use:** Failing tests, unexpected behavior  
**What you'll get:** Logic errors, incorrect assumptions

---

### Template 2.2: Comparing Expected vs Actual
```
This code should do X but it's doing Y instead:

Expected behavior: [describe what should happen]
Actual behavior: [describe what is happening]

Here's the code:

[paste code]

What's causing this difference?
```

**When to use:** When behavior doesn't match expectations  
**What you'll get:** Root cause analysis

---

### Template 2.3: Finding the Bug Location
```
I know there's a bug somewhere in this code, but I can't find it:

[paste code]

The bug causes: [describe symptom]

Can you identify where the bug is and what's wrong?
```

**When to use:** When you know something is wrong but not where  
**What you'll get:** Exact line numbers and explanation

---

## Category 3: Code Understanding

### Template 3.1: Function Explanation
```
Explain what this function does step-by-step:

[paste function]

Focus on: data flow, side effects, and potential issues.
```

**When to use:** Unfamiliar code, code review  
**What you'll get:** Clear explanation of what code does

---

### Template 3.2: Tracing Data Flow
```
I need to understand how data flows through this code:

[paste code]

Starting with input: [describe input]
What happens at each step? Where could things go wrong?
```

**When to use:** Complex logic, debugging data transformations  
**What you'll get:** Step-by-step data flow analysis

---

### Template 3.3: Finding All Usage
```
Show me all the places in this codebase where [function/variable] is used:

[paste relevant files or code]

I need to understand how it's being called and what happens when it [fails/returns False/throws error].
```

**When to use:** Understanding impact of changes  
**What you'll get:** Complete usage analysis

---

## Category 4: Performance Analysis

### Template 4.1: Finding Bottlenecks
```
This code is slow:

[paste code]

It processes [N] items in [X] seconds. This should take [Y] seconds.

Where's the performance bottleneck?
```

**When to use:** Performance issues  
**What you'll get:** Specific bottleneck identification

---

### Template 4.2: Algorithmic Complexity
```
What's the time complexity of this code?

[paste code]

How can I make it more efficient? What's the optimal approach?
```

**When to use:** Optimization opportunities  
**What you'll get:** Big-O analysis + optimization suggestions

---

## Category 5: Security & Best Practices

### Template 5.1: Security Review
```
Are there any security vulnerabilities in this code?

[paste code]

Focus on: SQL injection, XSS, authentication, authorization, data validation.
```

**When to use:** Security review, code audit  
**What you'll get:** Security issues identified

---

### Template 5.2: Defensive Code
```
How can I add defensive code to prevent this error from happening?

Current error: [paste error]
Code that caused it: [paste code]

I want to:
- Catch the error earlier with better validation
- Provide better error messages
- Prevent similar issues in the future
```

**When to use:** After fixing a bug, preventing recurrence  
**What you'll get:** Defensive programming patterns

---

## How to Use These Templates

### Step 1: Choose the Right Template
Pick the template that matches your current debugging phase:
- **Error Interpretation** - When you first encounter an error
- **Root Cause Diagnosis** - When investigating why something happens
- **Code Understanding** - When reading unfamiliar code
- **Performance Analysis** - When something is too slow
- **Security & Best Practices** - When improving code quality

### Step 2: Fill in Your Details
- Replace `[paste code]` with your actual code
- Replace `[describe symptom]` with your specific situation
- Include complete error messages, not just snippets

### Step 3: Ask Follow-up Questions
After getting AI's initial response, drill deeper:
- "Can you show me the fixed code?"
- "What's the best practice here?"
- "How do I test this fix?"
- "What could go wrong with this approach?"

### Step 4: Verify AI Suggestions
- Don't blindly copy-paste
- Understand WHY the fix works
- Test the suggestion
- Consider edge cases

---

## Pro Tips

### Making Better Prompts
✅ **DO:**
- Include complete error messages
- Show relevant code context
- Describe what you've already tried
- Ask for explanations, not just fixes

❌ **DON'T:**
- Say "fix my code" without context
- Paste hundreds of lines without explanation
- Skip error messages or stack traces
- Accept fixes you don't understand

### Iterating with AI
AI debugging is a conversation:
1. Start with error interpretation
2. Drill into root cause
3. Ask for fix suggestions
4. Request defensive code
5. Get test recommendations

### Building Your Mental Model
Use AI to learn, not just fix:
- Ask "why did this happen?"
- Request explanations with fixes
- Compare multiple approaches
- Build pattern recognition

---

## Examples from Workshop Bugs

### Example: Bug 1 (Config Error)
```
I'm getting this error:
KeyError: 'database'

Here's my config file:
[paste config.yaml]

Here's the code that loads it:
[paste load_config function]

What's wrong?
```

### Example: Bug 2 (Logic Error)
```
This test fails:
test_valid_emails() - expects True, gets False

Here's the validation function:
[paste validate_email function]

The test expects valid emails to return True, but they're returning False. What's wrong with the logic?
```

### Example: Bug 3 (Performance)
```
This code processes 10,000 rows in 45 seconds:

[paste process_file function]

Where's the bottleneck? How do I make it faster?
```

---

## Customizing These Templates

Feel free to:
- Add your own templates for common issues you face
- Combine templates (e.g., security review + performance analysis)
- Create project-specific variations
- Share useful prompts with your team

**Remember:** These templates are starting points. Adapt them to your specific needs and debugging style.

---

## Quick Reference Card

Print this and keep it at your desk:

```
ERROR? → Template 1.1 (Stack Trace) or 1.2 (Config)
TEST FAILING? → Template 2.1 (Test-Driven)
CONFUSING CODE? → Template 3.1 (Function Explanation)
TOO SLOW? → Template 4.1 (Bottlenecks)
SECURITY CONCERN? → Template 5.1 (Security Review)
NEED PREVENTION? → Template 5.2 (Defensive Code)
```

Happy debugging! 🐛🔍
