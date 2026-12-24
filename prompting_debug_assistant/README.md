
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
