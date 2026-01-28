# AI-Assisted Debugging Workflow Template

Use this template for each bug you encounter. Fill it out as you work through the debugging process.

---

## Bug #__: ___________________________

**Priority:** ☐ Critical  ☐ High  ☐ Medium  ☐ Low  
**Status:** ☐ Investigating  ☐ In Progress  ☐ Fixed  ☐ Verified

---

### Phase 1: UNDERSTAND 🔍

**What's the symptom/error?**
```
[Describe what you're seeing - error messages, unexpected behavior, etc.]




```

**What should happen instead?**
```
[Describe the expected behavior]




```

**What's the relevant code section?**
```
File: _________________
Function/Method: _________________
Lines: _________________
```

**AI Prompt I Used:**
```
[Paste the prompt you used to understand the error]




```

**What AI Told Me:**
```
[Summarize AI's explanation]




```

---

### Phase 2: DIAGNOSE 🎯

**What are 3 possible causes?**

1. _______________________________________________________________

2. _______________________________________________________________

3. _______________________________________________________________

**How can I test each hypothesis?**

| Hypothesis | Test Method | Result |
|------------|-------------|--------|
| 1. | | ☐ Yes ☐ No |
| 2. | | ☐ Yes ☐ No |
| 3. | | ☐ Yes ☐ No |

**AI Prompt I Used:**
```
[Paste the prompt you used for diagnosis]




```

**What's the actual root cause?**
```
[Describe the root cause you identified]




```

---

### Phase 3: FIX 🔧

**What's the minimal change needed?**
```
File: _________________
Change: 


[Describe or show the fix]
```

**Have I tested the fix?**
☐ Yes - tests pass  
☐ Yes - symptom gone  
☐ Yes - no new bugs introduced  
☐ No - need to test

**Did I break anything else?**
☐ Checked - all tests still pass  
☐ Need to verify

**AI Prompt I Used:**
```
[Paste the prompt you used to get the fix]




```

---

### Phase 4: PREVENT 🛡️

**What test prevents regression?**
```
[Describe or write the test that catches this bug]




```

**What logging/error handling helps future debugging?**
```
[Describe defensive code you added]




```

**What documentation should I add?**
```
[What should future developers know?]




```

**AI Prompt I Used:**
```
[Paste the prompt you used for prevention suggestions]




```

---

### Reflection 💭

**What did I learn?**
```
[What will you remember from debugging this?]




```

**What would I do differently next time?**
```
[How can you debug more efficiently?]




```

**Best AI prompt I used:**
```
[Which prompt was most helpful?]




```

---

### Time Tracking ⏱️

- Time to Understand: ______ minutes
- Time to Diagnose: ______ minutes  
- Time to Fix: ______ minutes
- Time to Prevent: ______ minutes
- **Total Time: ______ minutes**

---

## Notes & Observations

```
[Any additional notes, insights, or things to remember]









```

---

## Checklist Before Moving On

- [ ] Root cause identified and understood
- [ ] Fix applied and tested
- [ ] All tests pass
- [ ] No new bugs introduced
- [ ] Defensive code added
- [ ] Documentation updated (if needed)
- [ ] Committed changes with good commit message

---

**Status:** ☐ Complete  ☐ Needs Review  ☐ Blocked

**Blocked by:** _________________________________________________

**Next steps:** _________________________________________________

---

*Print multiple copies of this template or keep it digital. Use one per bug!*
