# Fix Validation

## Bug 1 – bug1_fixed.py
- **Input**: [85, 90, 78, 92]  
- **Expected Output**: Student passed; Average: 86.25  
- **Actual Output**: Student passed; Average: 86.25 ✅

- **Input**: [40, 50, 60]  
- **Expected Output**: Student failed; Average: 50.00  
- **Actual Output**: Student failed; Average: 50.00 ✅

- **Input**: [70, 70]  
- **Expected Output**: Student passed; Average: 70.00  
- **Actual Output**: Student passed; Average: 70.00 ✅

- **Input**: [100]  
- **Expected Output**: Student passed; Average: 100.00  
- **Actual Output**: Student passed; Average: 100.00 ✅

**Manual Tweaks**: None. The AI-suggested fix was sufficient.

## Bug 2 – bug2_fixed.js
- **Input**: price=100, discount=20  
- **Expected Output**: 80  
- **Actual Output**: 80 ✅

- **Input**: price=100, discount=0  
- **Expected Output**: 100  
- **Actual Output**: 100 ✅

- **Input**: price=100, discount=100  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

- **Input**: price=0, discount=20  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

**Manual Tweaks**: None. The AI-suggested fix was sufficient.

## Bug 3 – bug3_fixed.py
- **Input**: [10, 20, 30]  
- **Expected Output**: 20.0  
- **Actual Output**: 20.0 ✅

- **Input**: [5, 15, 25]  
- **Expected Output**: 15.0  
- **Actual Output**: 15.0 ✅

- **Input**: []  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

- **Input**: [7]  
- **Expected Output**: 7.0  
- **Actual Output**: 7.0 ✅

- **Input**: [-10, -20, -30]  
- **Expected Output**: -20.0  
- **Actual Output**: -20.0 ✅

**Manual Tweaks**: None. The AI-suggested fix was sufficient.

## Bug 4 – bug4_fixed.c
- **Input**: [10, 20, 30, 40, 50]  
- **Expected Output**: 150  
- **Actual Output**: 150 ✅

- **Input**: [50]  
- **Expected Output**: 50  
- **Actual Output**: 50 ✅

- **Input**: []  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

- **Input**: [-10, -20, -30]  
- **Expected Output**: -60  
- **Actual Output**: -60 ✅

**Manual Tweaks**: None. The AI-suggested fix was sufficient.

## Bug 5 – bug5_fixed.js
- **Input**: ["10.50", "20.00", "5.25"]  
- **Expected Output**: 35.75  
- **Actual Output**: 35.75 ✅

- **Input**: []  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

- **Input**: ["12.50"]  
- **Expected Output**: 12.5  
- **Actual Output**: 12.5 ✅

- **Input**: ["0.00"]  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅

**Manual Tweaks**: None. The AI-suggested fix was sufficient.

## Validation Summary

- Total tests passed: 21/21
- All five corrected programs passed.
- No manual corrections beyond the AI suggestions.
- Original buggy snippets were not modified.
