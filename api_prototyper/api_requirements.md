# API Requirements – CarShare Connect

## Domain

CarShare Connect is a peer-to-peer vehicle rental marketplace
dedicated to Puerto Rico. Vehicle owners list their personal
vehicles, renters reserve available vehicles, and the platform
earns a configurable commission from rental transactions.

The REST API supports a bilingual English and Spanish platform,
USD transactions, and web and future mobile applications.

## Target Users

- Renters: search, reserve, pay for, and review rental vehicles.
- Vehicle owners: register vehicles, manage availability,
  reservations, earnings, and payouts.
- Administrators: manage users, vehicle approvals, compliance,
  transactions, and platform operations.
- Customer support: manage disputes, incidents, claims, and
  rental assistance.

## Core Operations

1. Register users and authenticate existing accounts.
2. Submit and verify renter identity and driver eligibility.
3. Create, update, and manage vehicle listings.
4. Search available vehicles by location, dates, and price.
5. Create, retrieve, modify, and cancel reservations.
6. Process payments, refunds, commissions, and owner payouts.
7. Manage insurance coverage and protection eligibility.
8. Generate and record rental agreement acceptance.
9. Record vehicle pickup, return, and inspection reports.
10. Send messages and rental-related notifications.
11. Submit and retrieve rental reviews and ratings.
12. Manage administrative approvals, incidents, and audit records.

## Data Rules

- Every user, vehicle, and reservation must have a unique ID.
- User email addresses must be valid and unique.
- Passwords must contain at least 12 characters and be securely
  hashed before storage.
- User permissions must be enforced according to assigned roles.
- Vehicle identification numbers must be unique and validated.
- Vehicles must satisfy applicable eligibility requirements
  before becoming available for reservations.
- Vehicle locations must be within Puerto Rico.
- Daily rental prices must be greater than zero.
- Monetary values must use integer cents and USD currency.
- Commission percentages must be configurable between 0 and 100.
- Applied commission rates must be preserved for each transaction.
- Reservation end dates must occur after start dates.
- Overlapping active reservations for the same vehicle are prohibited.
- Reservation dates must use ISO 8601 timestamps stored in UTC.
- Local date and time display must use America/Puerto_Rico.
- Reservations cannot be confirmed without required identity,
  vehicle, payment, coverage, and agreement validations.
- Payment operations must support idempotency.
- Raw payment card information must not be stored.
- Review ratings must be integers between 1 and 5.
- Reviews must be associated with completed rentals.
- Invalid requests must return consistent JSON error responses.

## Non-Functional

### Performance

- Target p95 response time below 200ms for basic API operations
  under controlled prototype testing conditions.
- Target p95 vehicle search response time below 2 seconds.
- External provider latency must be measured separately.
- Collection endpoints must support pagination.
- Default page size: 20 records.
- Maximum page size: 100 records.

### Authentication and Authorization

- JWT bearer authentication for protected endpoints.
- Public access limited to designated endpoints.
- Role-based and resource-level access control.
- Expiring access tokens and secure token management.
- HTTPS required in production.
- Sensitive information must be protected from unauthorized access.

### Rate Limits

- General authenticated requests: 100 requests per minute per user.
- Public requests: 60 requests per minute per IP address.
- Authentication attempts: 5 requests per minute per IP address.
- Exceeded limits must return HTTP 429 Too Many Requests.
- Limits are proposed and subject to performance testing.

### Reliability and Scalability

- Production availability target: 99.9% per month.
- Initial capacity target: 500 concurrent users.
- Reservation and financial operations must preserve data integrity.
- External service failures must be handled safely.
- Database backups and recovery procedures must be established.

### API Standards and Documentation

- RESTful architecture with JSON request and response bodies.
- Versioned endpoints using the /api/v1 prefix.
- OpenAPI specifications in YAML and JSON.
- Appropriate HTTP methods and status codes.
- Interactive Swagger documentation.
- Automated unit and integration tests.
- Structured logging without exposing sensitive information.

### Compliance and Privacy

- Protect personal information and identity documents.
- Maintain auditable rental, payment, and agreement records.
- Support applicable Puerto Rico regulatory requirements.
- Insurance, licensing, taxation, and contractual requirements
  must be validated before commercial deployment.

## Prototype Scope

The initial prototype will implement a representative subset of
the defined operations using fictional data and simulated external
integrations.

Performance targets, rate limits, and security requirements are
proposed requirements, not verified production capabilities.

Commercial deployment requires additional security testing,
persistent storage, approved external providers, and legal review.
