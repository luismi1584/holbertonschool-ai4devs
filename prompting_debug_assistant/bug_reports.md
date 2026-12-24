# Structured Bug Reports

## Bug Report – bug1.py
- **Summary**: Syntax error prevents the student grade program from executing and displaying the average grade and pass or fail status.  
- **Root Cause**: The conditional statement `if average >= 70` is missing its required trailing colon. Python cannot parse the statement and raises a SyntaxError.  
- **Resolution**: AI suggested changing `if average >= 70` to `if average >= 70:`. The suggested correction was applied in `bug_fixes/bug1_fixed.py`. No additional manual fixes were needed. The corrected program displays "Student passed" and an average of 86.25 for the original input.  
- **Lesson Learned**: Always verify Python syntax, particularly the punctuation and indentation required by conditional statements. Syntax checking can detect these errors before execution.  

## Bug Report – bug2.js
- **Summary**: Logical error causes the product price to increase instead of decrease when a percentage discount is applied.  
- **Root Cause**: The expression `price + discountAmount` adds the discount to the original price instead of subtracting it. A $100 product with a 20% discount incorrectly costs $120.  
- **Resolution**: AI suggested replacing `price + discountAmount` with `price - discountAmount`. The suggested correction was applied in `bug_fixes/bug2_fixed.js`. No additional manual fixes were needed. The corrected program produces the expected final price of $80.  
- **Lesson Learned**: Valid syntax does not guarantee correct program logic. Verify arithmetic operations against the intended business requirements and test boundary conditions such as zero and full discounts.  

## Bug Report – bug3.py
- **Summary**: Runtime exception occurs when the average calculation function receives an empty list.  
- **Root Cause**: An empty list has a length of zero. The expression `total / count` attempts to divide by zero and raises a ZeroDivisionError.  
- **Resolution**: AI suggested adding a guard clause using `if not numbers:` followed by an indented `return 0` before performing the division. The suggested correction was applied in `bug_fixes/bug3_fixed.py`. No additional manual fixes were needed. The corrected function returns zero for an empty list and calculates averages normally for non-empty lists.  
- **Lesson Learned**: Validate input and handle edge cases before performing operations that may raise runtime exceptions. Guard clauses improve reliability and make exceptional conditions easier to understand.  

## Bug Report – bug4.c
- **Summary**: An off-by-one error causes the array summation function to exclude the final element and return an incorrect total.  
- **Root Cause**: The loop condition `i < size - 1` stops iteration before the final valid array index. The last value of 50 is skipped, producing a total of 100 instead of 150.  
- **Resolution**: AI suggested replacing `i < size - 1` with `i < size`. The suggested correction was applied in `bug_fixes/bug4_fixed.c`. No additional manual fixes were needed. The corrected loop processes every array element and produces the expected total of 150.  
- **Lesson Learned**: Understand zero-based indexing and exclusive loop boundaries. Test arrays containing one element, multiple elements, and zero logical elements to detect off-by-one errors.  

## Bug Report – bug5.js
- **Summary**: Data type misuse causes the shopping cart program to concatenate prices instead of calculating their numeric total.  
- **Root Cause**: The prices are represented as strings. JavaScript implicitly converts the accumulator to a string when executing `total += price;`, resulting in string concatenation rather than numeric addition.  
- **Resolution**: AI suggested replacing `total += price;` with `total += Number(price);`. The suggested correction was applied in `bug_fixes/bug5_fixed.js`. No additional manual fixes were needed. The corrected program produces the expected numeric total of $35.75.  
- **Lesson Learned**: Understand implicit type coercion and explicitly convert numeric strings before arithmetic operations. Validate data types and input values to prevent unexpected behavior.  
