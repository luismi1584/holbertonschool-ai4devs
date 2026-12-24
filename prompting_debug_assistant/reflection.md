# Reflection on AI-Assisted Debugging

## Introduction

Throughout this project, I investigated five intentionally buggy programs
written in Python, JavaScript, and C. The bugs included a syntax error,
a logical error, a runtime exception, an off-by-one error, and data type
misuse. I used ChatGPT to identify root causes, recommend corrections,
and explain the reasoning behind each solution. I then applied the
suggestions, tested the corrected programs, and documented the results.
The experience demonstrated how artificial intelligence can support
debugging while still requiring human judgment and verification.

## AI Strengths

The easiest bugs for the AI to solve were the missing colon in Python
and the incorrect arithmetic operator in the JavaScript discount
calculator. Both problems had clear causes and required small,
targeted corrections. The AI also correctly identified the off-by-one
error in the C program, recommending `i < size` instead of
`i < size - 1`. These explanations were valuable because they addressed
the underlying causes rather than simply providing corrected code.
Overall, AI made the debugging process faster by reducing the time
needed to investigate familiar programming errors.

## AI Weaknesses

The runtime exception and JavaScript type coercion required more
contextual reasoning. Returning zero for an empty list was appropriate
for this project, but another application might require an exception
instead. Similarly, converting shopping cart prices with `Number()`
corrected the concatenation problem but did not address invalid
numeric strings or every monetary precision concern. Although the AI
provided suitable corrections for all five reported defects, its
recommendations did not guarantee complete program correctness.
My trust in AI suggestions is therefore conditional rather than
absolute. Successful results must be supported by independent testing.

## Human Role

Human judgment was essential when defining intended behavior, selecting
test cases, and determining whether the suggested corrections were
appropriate. For example, testing an empty list, a full discount,
and a single array element helped evaluate behavior beyond the
original inputs. I also preserved the buggy programs and stored the
corrected versions separately to maintain reproducibility. No
additional source code corrections were required beyond the AI
suggestions for the selected tests. However, reviewing the logic,
executing tests, and documenting actual results remained human
responsibilities. These activities helped prevent blind acceptance
of automatically generated solutions.

## Conclusion

This project showed that AI is most effective as a collaborative
debugging assistant rather than a replacement for software engineers.
It can accelerate diagnosis, explain unfamiliar concepts, and suggest
practical solutions. Nevertheless, developers must understand the
requirements, evaluate recommendations, and verify results before
accepting changes. In real-world applications, incorrect assumptions
can introduce new defects or security vulnerabilities. I learned
that combining AI assistance with systematic testing, critical
thinking, and structured documentation creates a more reliable
debugging workflow. Moving forward, I intend to use AI as a learning
and productivity tool while maintaining responsibility for the
correctness of my code.
