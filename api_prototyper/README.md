# API Prototyper – CarShare Connect

AI-assisted REST API prototyping for a peer-to-peer vehicle
rental marketplace in Puerto Rico.

## Task 0 - Define API Requirements

The api_requirements.md document defines the application domain,
target users, 12 core operations, data validation rules, and
non-functional requirements.

## Proposed Tools

- Python and FastAPI
- OpenAPI and Swagger UI
- Postman
- pytest and HTTPX
- Git and GitHub

## Project Status

Educational prototype and future application development foundation.
Not approved for commercial deployment.

## Task 1 - Generate API Specification

Generated equivalent OpenAPI 3.0.3 specifications:

- api_specification.yaml
- api_specification.json

The initial API contract defines five unique paths and eight
HTTP operations covering authentication, vehicle CRUD,
vehicle search, and API health.

Features include JWT authentication, pagination, filtering,
request validation, standardized errors, and proposed rate limits.

Both specifications are validated using openapi-spec-validator
and compared for structural equivalence.

The specifications describe intended behavior. Authentication,
authorization, persistence, and rate limiting require backend
implementation and testing.
