#!/usr/bin/env python3

def calculate_average(grades):
    total = sum(grades)
    average = total / len(grades)
    return average


grades = [85, 90, 78, 92]
average = calculate_average(grades)

if average >= 70:
    print("Student passed")
else:
    print("Student failed")

print(f"Average: {average:.2f}")
