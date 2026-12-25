# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve code readability, maintainability, and performance without changing existing behavior  
  - **Input**: Source function or module in [LANGUAGE]  
  - **Output**: Refactored code with explanations of improvements  

- **Style Enforcement**
  - **Goal**: Enforce consistent naming, formatting, and coding standards  
  - **Input**: Source code and [STYLE_GUIDE]  
  - **Output**: Rewritten code with consistent style and formatting  

- **Code Review**
  - **Goal**: Identify code quality issues, security risks, and maintainability concerns  
  - **Input**: Source code and [PROJECT_REQUIREMENTS]  
  - **Output**: Structured review with findings and recommended improvements  

## Debugging
- **Root Cause Analysis**
  - **Goal**: Identify the underlying cause of unexpected program behavior  
  - **Input**: Source code, expected behavior, actual behavior, and [ERROR_LOGS]  
  - **Output**: Root cause explanation, suggested correction, and validation steps  

- **Runtime Error Investigation**
  - **Goal**: Diagnose and resolve exceptions that occur during program execution  
  - **Input**: Source code, stack trace, and [EXECUTION_ENVIRONMENT]  
  - **Output**: Exception diagnosis, corrected code, and prevention recommendations  

- **Logical Error Correction**
  - **Goal**: Correct program logic that produces incorrect results  
  - **Input**: Source code, [EXPECTED_OUTPUT], and actual output  
  - **Output**: Corrected logic with explanations and test cases  

## Documentation
- **README Generation**
  - **Goal**: Create clear project documentation for developers and users  
  - **Input**: Project description, dependencies, installation steps, and [USAGE_EXAMPLES]  
  - **Output**: Structured README with setup, usage, and project information  

- **API Documentation**
  - **Goal**: Document API endpoints, parameters, responses, and error handling  
  - **Input**: API source code, endpoint definitions, and [API_REQUIREMENTS]  
  - **Output**: Structured API documentation with request and response examples  

- **Code Explanation**
  - **Goal**: Explain complex code and its underlying programming concepts  
  - **Input**: Source code and [TARGET_AUDIENCE]  
  - **Output**: Clear technical explanation with examples and relevant concepts  

## Testing
- **Unit Test Generation**
  - **Goal**: Verify individual functions and components against expected behavior  
  - **Input**: Source function, expected behavior, and [TEST_FRAMEWORK]  
  - **Output**: Unit test suite covering normal and exceptional conditions  

- **Edge Case Identification**
  - **Goal**: Identify unusual inputs and boundary conditions that may cause failures  
  - **Input**: Source code, input constraints, and [FUNCTIONAL_REQUIREMENTS]  
  - **Output**: Edge case scenarios with expected results and suggested tests  

- **Regression Testing**
  - **Goal**: Ensure code changes do not break previously working functionality  
  - **Input**: Original code, modified code, and [EXISTING_TESTS]  
  - **Output**: Regression test cases and recommended validation steps  
