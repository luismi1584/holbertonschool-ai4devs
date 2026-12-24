# AI Debug Log

**AI Assistant**: ChatGPT

**Prompt Used for Each Snippet**: This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?

## Bug 1 – bug1.py
**AI Diagnosis**: The if statement is missing its required trailing colon. Python cannot parse the conditional statement and raises a SyntaxError.  
**Suggested Fix**: Change `if average >= 70` to `if average >= 70:`.  
**Alternative Fixes Tested**: None.  
**Result**: Fix works as expected. The program prints "Student passed" and "Average: 86.25".  

## Bug 2 – bug2.js
**AI Diagnosis**: The discount amount is added to the original price instead of being subtracted. The program executes successfully but increases the price rather than reducing it.  
**Suggested Fix**: Change `price + discountAmount` to `price - discountAmount`.  
**Alternative Fixes Tested**: None.  
**Result**: Fix works as expected. The final price is $80 instead of $120.  

## Bug 3 – bug3.py
**AI Diagnosis**: When the input list is empty, its length is zero. Dividing the total by zero raises a ZeroDivisionError.  
**Suggested Fix**: Add a guard clause using `if not numbers:` followed by an indented `return 0` at the beginning of the function.  
**Alternative Fixes Tested**: None.  
**Result**: Fix works as expected. Non-empty lists return their correct averages, and an empty list returns 0 without raising an exception.  

## Bug 4 – bug4.c
**AI Diagnosis**: The loop condition uses size - 1 as its exclusive upper boundary. Consequently, the loop stops before processing the last array element.  
**Suggested Fix**: Change `i < size - 1` to `i < size`.  
**Alternative Fixes Tested**: None.  
**Result**: Fix works as expected. The program compiles successfully and returns the correct total of 150 instead of 100.  

## Bug 5 – bug5.js
**AI Diagnosis**: The prices are strings. JavaScript's addition operator performs string concatenation when one operand is a string, rather than performing numeric addition.  
**Suggested Fix**: Change `total += price;` to `total += Number(price);`.  
**Alternative Fixes Tested**: None.  
**Result**: Fix works as expected. The shopping cart total is $35.75 instead of a concatenated string.  
