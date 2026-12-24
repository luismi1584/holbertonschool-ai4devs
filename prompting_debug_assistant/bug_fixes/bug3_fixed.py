#!/usr/bin/env python3

def calculate_average(numbers):
    if not numbers:
        return 0

    total = sum(numbers)
    count = len(numbers)
    return total / count


datasets = [
    [10, 20, 30],
    [5, 15, 25],
    []
]

for dataset in datasets:
    result = calculate_average(dataset)
    print(f"Average of {dataset}: {result}")
