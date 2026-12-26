# Monolithic Architecture

## Application Overview

CarShare Connect is a proposed peer-to-peer vehicle rental
marketplace dedicated to Puerto Rico.

The application connects independent vehicle owners with
verified renters and generates revenue through configurable
commissions on rental transactions.

The proposed architecture is a modular monolith containing
eight internal business modules within one backend application.

The modules share a central relational database but maintain
clearly defined responsibilities and internal interfaces.

## Architecture Diagram

The architecture diagram is provided in:

monolith_architecture.mmd

## Components

### M01 - Identity and Access

Manages user registration, authentication, sessions, identity
verification, driver's license verification, authorization,
account status, and role-based access control.

Supports owners, renters, administrators, and support personnel.

Privileged accounts require multi-factor authentication.

Sensitive identity information must be encrypted and restricted
to authorized personnel.

Requirements: CF-01.

### M02 - Vehicle Management

Manages vehicle listings, photographs, ownership verification,
registration, inspection records, maintenance, recall status,
rental eligibility, pricing, and availability settings.

Vehicles must not become available for rental until applicable
eligibility and insurance requirements have been satisfied.

Requirements: CF-02.

### M03 - Search and Reservations

Manages vehicle discovery, location filtering, date availability,
temporary booking holds, reservation confirmation, extensions,
cancellations, and rental status.

Database-level concurrency controls prevent overlapping
confirmed reservations for the same vehicle.

The module coordinates renter verification, vehicle eligibility,
insurance coverage, rental agreements, and payment status
before confirming reservations.

Requirements: CF-03, CF-04.

### M04 - Payments and Commissions

Manages payment authorization, payment capture, platform
commissions, taxes, adjustments, refunds, chargebacks,
financial records, reconciliation, and vehicle owner payouts.

Integrates with an approved marketplace payment provider.

Monetary amounts use integer minor units or fixed-point
decimal representations.

Commission policies are versioned and recorded at booking.

Financial operations use idempotency controls to prevent
duplicate charges, refunds, and payouts.

Raw payment card numbers and security codes are not stored.

Requirements: CF-05.

### M05 - Insurance and Compliance

Manages rental-period insurance eligibility, coverage records,
insurance documents, incident reports, claims, electronic
agreements, and regulatory records.

Preserves accepted contract versions, acceptance timestamps,
and applicable rental and driver information.

Prevents rental confirmation when mandatory coverage or
compliance conditions have not been satisfied.

The module supports compliance workflows but does not
independently establish legal or insurance approval.

Requirements: CF-06, CF-07.

### M06 - Rental Operations

Manages vehicle pickup, return, mileage, fuel or battery levels,
condition inspections, photographs, rental extensions,
late returns, tolls, and additional charges.

Supports authorized Puerto Rico pickup and delivery locations,
hurricane-related disruptions, and incident reporting.

Inspection records may be captured during limited connectivity,
but authoritative updates require server-side validation.

Requirements: CF-08, CF-12.

### M07 - Communication and Trust

Manages owner-renter messaging, notifications, reviews,
complaints, moderation, and dispute communication.

Only eligible participants may review completed rentals.

Integrates with email, SMS, and future push notification
providers.

Notification failures must not invalidate successfully
confirmed reservations or completed payments.

Requirements: CF-09, CF-10.

### M08 - Administration and Audit

Provides authorized administrative access to user management,
vehicle approval, reservation oversight, financial reporting,
commission policies, compliance records, and dispute management.

Records sensitive administrative actions in audit logs.

Access to identity, financial, and insurance records follows
least privilege and separation of duties.

Requirements: CF-11.

## Supporting Components

- Frontend application: Responsive bilingual web interface
  for renters, owners, administrators, and support personnel.

- Future mobile applications: iOS and Android clients using
  the same authorized backend API.

- Reverse proxy: HTTPS termination, request routing,
  request size limits, and rate limiting.

- REST API: Central application interface responsible for
  request validation, authentication, authorization,
  routing, and consistent error responses.

- Shared data access layer: Provides controlled database
  access, transactions, migrations, and persistence.

- PostgreSQL database: Stores relational application data,
  reservations, financial records, and audit information.

- Private object storage: Stores vehicle photographs,
  inspection evidence, contracts, and restricted documents.

- Integration adapters: Encapsulate external provider APIs
  and prevent provider-specific logic from spreading
  throughout the business modules.

- Background job handlers: Process notifications,
  reconciliation, retryable tasks, and other asynchronous work.

- Optional Redis infrastructure: Supports caching and
  background task queues when justified by actual demand.

- Backup infrastructure: Supports encrypted database
  backups, document recovery, and restoration testing.

- Monitoring infrastructure: Collects operational metrics,
  application errors, health checks, and security alerts.

## Internal Module Boundaries

The eight business modules belong to the same backend
application and are not independently deployed microservices.

Modules communicate through documented internal interfaces.

Each module owns its business rules and logical data domain.

Other modules must not bypass those rules through unrestricted
direct writes to another module's data.

The central database supports transactions spanning related
operations when necessary.

The background job handlers may run in a separate worker
process using the same application code and release version.

The worker is not an independently owned business service.

The modular design reduces unnecessary coupling and supports
possible future extraction of selected modules into services.

## Proposed Technology Stack

- Frontend: React and TypeScript.
- Backend: Python and Django.
- API: Django REST Framework.
- Database: PostgreSQL.
- Object storage: S3-compatible private storage.
- Background processing: Django worker or Celery.
- Optional queue and cache: Redis.
- Containerization: Docker.
- API documentation: OpenAPI.
- Testing: pytest, Django tests, and Playwright.

These technologies are proposed and have not been finalized.

## Reservation Integrity

Reservation availability must be enforced by the authoritative
database rather than frontend availability displays.

A proposed PostgreSQL implementation uses transactional
booking operations and an exclusion constraint to prevent
overlapping active reservations for the same vehicle.

Rental periods use half-open time intervals so that adjacent
reservations do not overlap mathematically.

Operational preparation and cleaning buffers must also be
included when determining actual vehicle availability.

Temporary booking holds must have expiration timestamps.

Expired holds must be released through controlled database
transactions before conflicting bookings can be accepted.

The database remains authoritative even when caching is used.

Reservation extensions must pass the same availability,
coverage, and payment validation as initial bookings.

## Payment and Commission Integrity

Payment processing is delegated to an approved marketplace
payment provider.

The platform maintains internal financial records and
reconciles them against provider transactions.

Every reservation records the applicable pricing and
commission policy at the time of booking.

Commission changes must not retroactively modify previously
agreed financial terms.

Payment operations must support unique idempotency keys.

Provider webhook signatures must be verified.

Repeated webhook events must not duplicate financial effects.

External payment calls cannot participate directly in a
local database transaction.

The application must use persistent payment states,
retryable jobs, reconciliation, and compensating actions
to handle partial failures.

A failed booking confirmation after successful payment
must trigger a controlled recovery or refund workflow.

Owner payouts must follow approved settlement policies,
including applicable holds, refunds, disputes, and claims.

## Data Management

The central relational database is expected to include
logical domains for:

- Users, roles, and verification records.
- Vehicles, listings, and availability.
- Reservations and rental status history.
- Payments, commissions, refunds, and payouts.
- Insurance coverage and incident records.
- Contracts and electronic acceptance records.
- Inspections and document metadata.
- Messages, reviews, and disputes.
- Administrative audit records.

Sensitive files are stored in private object storage.

Database records retain authorized references to these files.

Identity documents must not be publicly accessible.

The final entity relationships, database constraints,
indexes, and retention policies require further design.

## Security and Privacy

- Enforce HTTPS for client and external API communication.
- Encrypt sensitive information in transit and at rest.
- Validate authorization for every protected resource.
- Require multi-factor authentication for privileged users.
- Use payment tokenization through the payment provider.
- Store secrets outside source code.
- Validate uploaded files and restrict access to documents.
- Verify external webhook authenticity.
- Apply rate limiting and abuse prevention.
- Prevent sensitive personal information from entering logs.
- Record administrative and financial actions.
- Maintain encrypted backups and test restoration procedures.
- Define legally appropriate retention and deletion policies.
- Follow applicable PCI DSS requirements and OWASP guidance.

## Puerto Rico Compliance Considerations

The architecture supports compliance-related capabilities
identified in app_concept.md.

Relevant research references include:

- Puerto Rico Vehicle and Traffic Law, Act 22-2000,
  particularly Articles 18.01 and 18.02.
- Puerto Rico Public Service Law, Act 109-1962.
- Applicable NTSP vehicle rental regulations.
- Puerto Rico compulsory automobile liability insurance
  legislation, Act 253-1995.
- Puerto Rico Electronic Transactions Act, Act 148-2006.
- House Resolution 112 of 2025 and related legislative research.
- Applicable consumer protection, privacy, and tax requirements.

The application must support secure driver and vehicle records,
rental-period insurance verification, versioned agreements,
transparent pricing, incident documentation, and audit records.

The applicability and current status of legal requirements
must be confirmed with qualified Puerto Rico professionals
and relevant regulatory authorities.

The architecture does not establish operating authorization,
insurance coverage, or legal compliance certification.

Commercial activation remains prohibited until the launch
preconditions documented in app_concept.md are satisfied.

## Scalability and Availability

The initial design targets are inherited from app_concept.md:

- 10,000 registered users.
- 1,000 active vehicle listings.
- 500 concurrent active users.
- 100 concurrent booking requests.
- Search response time below 2 seconds at the 95th percentile.
- Target production availability of 99.9 percent monthly.

These are proposed engineering targets and require testing.

The application can initially run as a single backend
deployment and later scale horizontally behind a load balancer.

Multiple replicas of the same backend do not transform
the application into a microservices architecture.

Application instances should avoid storing essential session
or booking state only in local process memory.

Database indexes, connection pooling, query optimization,
background processing, and caching may improve performance.

The database remains authoritative for reservations and
financial records.

## Failure Handling and Recovery

- Identity provider unavailable: Prevent new approvals
  until verification can be completed.

- Insurance provider unavailable: Do not confirm bookings
  without authoritative evidence of valid required coverage.

- Payment provider unavailable: Preserve a recoverable
  pending state and avoid duplicate payment attempts.

- Notification provider unavailable: Queue retryable
  notifications without reversing successful bookings.

- Database unavailable: Reject authoritative reservation
  and financial updates until reliable access is restored.

- Network interruption during inspections: Preserve local
  inspection drafts and synchronize after reconnection.

- Hurricane or power outage: Activate documented recovery,
  customer communication, and emergency cancellation procedures.

Recovery time and recovery point objectives require
future business impact analysis and testing.

## Advantages

- Simpler initial deployment and release management.
- Lower initial operational complexity.
- Easier local development and debugging.
- Centralized database transactions.
- Reduced internal network communication overhead.
- Consistent security and audit controls.
- Suitable foundation for a small development team.
- Clear module boundaries support future architectural evolution.

## Disadvantages

- Modules share a deployment lifecycle.
- A serious application failure may affect multiple features.
- Individual modules cannot be independently scaled.
- The central database may become a performance bottleneck.
- Poor module boundaries can create excessive coupling.
- Larger releases may increase testing and deployment risk.
- External provider failures require explicit isolation.

## Architecture Decision Status

The modular monolith is a proposed architecture candidate
for the initial CarShare Connect commercial MVP.

The final architecture decision will be made after comparing
the monolithic and microservices alternatives.

The comparison must evaluate scalability, cost, maintainability,
security, availability, data consistency, operational complexity,
and the needs of the initial development team.

No payment, insurance, identity, mapping, or hosting provider
has been finalized.

## AI-Assisted Design Process

AI assistance was used to organize the application into
business modules, generate the Mermaid architecture diagram,
describe component responsibilities, and identify important
security, financial, and operational constraints.

The architecture preserves the twelve core feature groups
defined in app_concept.md.

The proposed design requires human review, technical
validation, regulatory confirmation, and implementation
testing before commercial use.
