
# Prompting Debug Assistant

This project explores AI-assisted debugging, root cause
analysis, bug reproduction, testing, and documentation.

## Task 0 - Collect or Create Buggy Snippets

Five intentionally defective programs written in Python,
JavaScript, and C.

The snippets cover:

- Syntax errors
- Logical errors
- Runtime exceptions
- Off-by-one errors
- Data type misuse

The original buggy snippets are stored in bug_snippets/.
Their intended behavior is documented in bug_descriptions.md
inside the same directory.

## Task 1 - Debug with AI Assistance

ChatGPT was used to investigate the five intentional bugs,
identify their root causes, and recommend targeted fixes.

The AI-suggested fixes were tested using temporary copies
of the original programs.

The AI diagnoses, suggested fixes, alternative fixes
tested, and validation results are documented in
bug_snippets/ai_debug_log.md.

The original buggy snippets remain unchanged.

## Task 2 - Validate and Fix Code

The five AI-suggested corrections were implemented
and saved as separate files in bug_fixes/.

Validation included original inputs, boundary conditions,
edge cases, and regression tests.

All 21 test cases passed successfully.

Test inputs, expected outputs, actual outputs, and
manual adjustment details are documented in
bug_fixes/fix_validation.md.

No manual tweaks beyond the AI suggestions were needed.
The original buggy snippets remain unchanged.

## Task 3 - Write Structured Bug Reports

Formal debugging reports for all five bugs are
documented in bug_reports.md.

Each report includes:

- Original file name
- Bug summary
- Root cause analysis
- Resolution and AI-suggested correction
- Manual adjustment details
- Lessons learned

The reports consolidate the findings from the original
buggy snippets, AI debugging sessions, and validation
of the corrected programs.

The original and corrected source files remain unchanged.

## Task 4 - Reflect on AI-Assisted Debugging

A structured reflection is documented in reflection.md.

The reflection evaluates:

- AI debugging strengths and weaknesses
- Relative difficulty of the five bugs
- Trust in AI-generated recommendations
- Human judgment and independent verification
- Debugging productivity
- AI applications in real-world software engineering

The project demonstrates the importance of combining
AI assistance with systematic testing, critical thinking,
and structured debugging documentation.
