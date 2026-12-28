# Copilot Productivity Sprint - Benchmark Tasks

## Overview

Three independent Python programming tasks based on
CarShare Connect, a peer-to-peer vehicle rental marketplace.

Each task will be completed twice:

- Series A: Traditional development without AI.
- Series B: Development with AI assistance.

Both series must satisfy identical acceptance criteria.

## Task 1 - User Registration Validation

**Estimated Time:** 15-20 minutes

**File:** user_validation.py

**Requirements:**

- Implement validate_user(name, email, password).
- Reject empty or whitespace-only names.
- Validate a simplified email format.
- Email must contain exactly one @ character.
- Email must have a nonempty local part and domain.
- Domain must contain a dot with nonempty parts.
- Email must not contain whitespace.
- Password must contain at least 12 characters.
- Password must include an uppercase letter and a digit.
- Return validation results without exposing the password.

**Inputs:**

- name: string
- email: string
- password: string

Example:

    name = "Test User"
    email = "user@example.com"
    password = "TestPassword123"

**Outputs:**

A dictionary containing:

    {"valid": True, "errors": []}

Invalid inputs return valid=False and a list of error messages.

**Acceptance Criteria:**

- Valid registration data returns True.
- Empty names are rejected.
- Invalid email addresses are rejected.
- Short passwords are rejected.
- Passwords without uppercase letters are rejected.
- Passwords without digits are rejected.
- Multiple validation errors are reported together.
- Password values are never included in the output.

## Task 2 - Rental Cost Calculator

**Estimated Time:** 15-20 minutes

**File:** rental_calculator.py

**Requirements:**

- Implement calculate_rental(daily_price_cents, days,
  commission_percent).
- Calculate the gross rental amount.
- Calculate the platform commission.
- Calculate the owner's earnings.
- Use integer cents for monetary calculations.
- Round fractional commission cents down.
- Reject invalid numeric inputs using ValueError.
- Accept only integers, excluding boolean values.

**Inputs:**

- daily_price_cents: positive integer
- days: positive integer
- commission_percent: integer between 0 and 100

Example:

    daily_price_cents = 6000
    days = 5
    commission_percent = 20

**Outputs:**

    {
        "gross_cents": 30000,
        "commission_cents": 6000,
        "owner_earnings_cents": 24000
    }

**Acceptance Criteria:**

- Gross amount equals daily price multiplied by days.
- Commission is calculated using the supplied percentage.
- Owner earnings equal gross amount minus commission.
- Zero and negative rental prices are rejected.
- Zero and negative rental durations are rejected.
- Commission percentages outside 0-100 are rejected.
- Commission percentages of 0 and 100 are supported.
- Fractional commission cents are rounded down.
- Non-integer inputs raise ValueError.

The commission is illustrative and does not represent
an approved commercial pricing policy.

## Task 3 - Vehicle Search and Filtering

**Estimated Time:** 20-25 minutes

**File:** vehicle_search.py

**Requirements:**

- Implement search_vehicles(vehicles, municipality,
  max_price_cents).
- Return only available vehicles.
- Filter by municipality without case sensitivity.
- Filter by maximum daily rental price.
- Sort results by daily price in ascending order.
- Preserve original order when prices are equal.
- Do not modify the original vehicle list.
- Assume vehicle records contain valid fields.

**Inputs:**

- vehicles: list of dictionaries
- municipality: string
- max_price_cents: positive integer

Example vehicle records:

    [
        {
            "id": 1,
            "municipality": "Aguadilla",
            "daily_price_cents": 6000,
            "available": True
        },
        {
            "id": 2,
            "municipality": "Aguadilla",
            "daily_price_cents": 4500,
            "available": True
        },
        {
            "id": 3,
            "municipality": "Aguadilla",
            "daily_price_cents": 4000,
            "available": False
        }
    ]

Example search:

    municipality = "aguadilla"
    max_price_cents = 6000

**Outputs:**

A list of matching vehicle dictionaries sorted by price.

For the example, the returned vehicle IDs must be [2, 1].

**Acceptance Criteria:**

- Only available vehicles are returned.
- Municipality matching is case-insensitive.
- Vehicles above the maximum price are excluded.
- Vehicles equal to the maximum price are included.
- Results are sorted from lowest to highest price.
- Equal-price vehicles retain their original order.
- An empty input list returns an empty list.
- No matching vehicles returns an empty list.
- The original vehicle list remains unchanged.

## Benchmark Conditions

- Use the same Python version for both series.
- Use identical requirements and acceptance criteria.
- Start each implementation from an empty source file.
- Do not reuse Series A code in Series B.
- Use the Python standard library for implementation.
- Use equivalent pytest acceptance tests for both series.
- Include implementation, debugging, and testing in timing.
- Include AI interaction time in Series B.
- Record actual results rather than estimated measurements.
- Record unfinished tasks honestly.

## Productivity Metrics

For each task and series, record:

- Actual development time in minutes.
- Source lines of code using wc -l.
- Number of tests passed and failed.
- Test coverage percentage.
- Bugs identified during development.
- Code readability and maintainability observations.
- AI assistance used, when applicable.

Productivity gain:

    ((baseline_time - ai_time) / baseline_time) * 100

## Experimental Limitations

Completing the same tasks twice may introduce a learning
effect that benefits the second series.

The benchmark measures individual performance on three
small programming tasks and cannot establish universal
AI productivity improvements.

## References

- Holberton Copilot Productivity Sprint sample tasks.
- https://docs.python.org/3/library/stdtypes.html
