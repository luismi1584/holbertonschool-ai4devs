# Microservices Architecture

## Application Overview

CarShare Connect is a proposed peer-to-peer vehicle rental
marketplace dedicated to Puerto Rico.

The platform connects independent vehicle owners with
verified renters and earns configurable commissions
from eligible rental transactions.

This architecture decomposes the application into eight
independently deployable business services.

Each service owns its business logic, application interface,
and authoritative data domain.

The architecture preserves the twelve core feature groups
defined in app_concept.md.

## Architecture Diagram

The architecture diagram is provided in:

microservices_architecture.mmd

## Services

### S01 - Identity and Access

Manages user registration, authentication, authorization,
identity verification, driver's license verification,
account status, roles, and privileged access controls.

Owns the Identity Database.

Integrates with an external identity verification provider.

Publishes identity verification and account status events.

Privileged accounts require multi-factor authentication.

Requirements: CF-01.

### S02 - Vehicle Management

Manages vehicle listings, ownership verification,
registration, inspections, maintenance, recall status,
vehicle eligibility, photographs, and owner pricing.

Owns the Vehicle Database.

Publishes vehicle approval, eligibility, pricing, and
listing status events.

The Reservation Service owns authoritative booking
availability and reservation time intervals.

Requirements: CF-02.

### S03 - Search and Reservations

Manages vehicle discovery, search filters, availability,
temporary booking holds, reservations, cancellations,
extensions, and authoritative reservation status.

Owns the Reservation Database.

Coordinates identity, vehicle eligibility, insurance,
contract acceptance, and payment requirements.

Acts as the booking saga orchestrator.

Enforces database-level reservation concurrency controls.

Search projections may use eventually consistent data,
but booking confirmation requires authoritative validation.

Requirements: CF-03, CF-04.

### S04 - Payments and Commissions

Manages payment authorization, capture, commissions,
taxes, adjustments, refunds, chargebacks, reconciliation,
financial records, and vehicle owner payouts.

Owns the Financial Database.

Integrates with an approved marketplace payment provider.

Uses integer minor units or fixed-point decimal amounts.

Preserves historical pricing and commission policy versions.

Processes payment operations and provider events using
persistent idempotency controls.

Raw payment card numbers and security codes are not stored.

Requirements: CF-05.

### S05 - Insurance and Compliance

Manages rental-period coverage verification, insurance
records, claims, incident documentation, electronic
agreements, and regulatory records.

Owns the Compliance Database.

Integrates with an approved insurance provider.

Publishes coverage eligibility and compliance status events.

Preserves accepted contract versions and acceptance evidence.

Supports compliance workflows but does not establish
legal authorization or insurance coverage independently.

Requirements: CF-06, CF-07.

### S06 - Rental Operations

Manages vehicle pickup, return, condition inspections,
mileage, fuel or battery levels, tolls, late returns,
incident reporting, and additional charge requests.

Owns the Rental Operations Database.

Publishes pickup, return, inspection, and incident events.

Coordinates rental status with the Reservation Service.

Supports authorized Puerto Rico pickup locations and
hurricane-related operational procedures.

Requirements: CF-08, CF-12.

### S07 - Communication and Trust

Manages secure messaging, notifications, reviews,
complaints, moderation, and dispute communication.

Owns the Communication Database.

Consumes reservation, payment, and rental events to
generate appropriate customer notifications.

Integrates with email, SMS, and future push providers.

Verifies completed rentals before accepting reviews.

Notification failures must not invalidate successful
reservations or financial transactions.

Requirements: CF-09, CF-10.

### S08 - Administration and Audit

Manages administrative workflows, operational reports,
policy configuration, compliance oversight, and audit
records.

Owns the Administration Database.

Consumes authorized events to build reporting projections.

Administrative changes are performed through authorized
service APIs or validated commands.

The service must not directly modify another service's
database.

Financial and compliance reports must identify their
data freshness and reconciliation status.

Requirements: CF-11.

## Supporting Components

- API Gateway: Provides HTTPS entry, request routing,
  authentication checks, rate limiting, and request limits.

- Frontend: Responsive Spanish and English web application
  for renters, owners, administrators, and support staff.

- Future mobile applications: iOS and Android clients
  communicating through the API Gateway.

- Event broker: RabbitMQ or an equivalent messaging system
  supporting asynchronous communication between services.

- Dead letter queue: Isolates messages that cannot be
  processed after controlled retry attempts.

- Private object storage: Stores photographs, contracts,
  inspection evidence, and restricted identity documents.

- Optional Redis cache: Supports search and other
  non-authoritative cached data.

- Observability infrastructure: Collects centralized logs,
  metrics, distributed traces, and operational alerts.

- Backup infrastructure: Supports encrypted backups,
  restoration testing, and disaster recovery.

## Independent Deployment

Each business service has its own application lifecycle,
configuration, tests, deployment artifact, and data ownership.

Services can be deployed and scaled independently.

Service interfaces must be documented and versioned.

A deployment must remain compatible with supported
versions of dependent service interfaces.

Shared libraries must not introduce mandatory coordinated
releases across all services.

Independent deployment requires automated testing,
deployment pipelines, and rollback procedures.

## Database per Service

Each service owns a separate logical database.

The proposed database technology is PostgreSQL.

The eight logical databases may initially share managed
physical infrastructure to reduce costs.

Each service uses separate database credentials and
permissions.

Services must not read or write another service's
database directly.

Cross-service information is exchanged through documented
APIs, events, or authorized reporting projections.

Physical database isolation may be introduced when
security, availability, or scaling requirements justify it.

Shared physical infrastructure remains a potential
common failure point.

## Data Ownership

The proposed authoritative data domains are:

- S01: Users, roles, authentication, verification records.
- S02: Vehicles, listings, ownership, eligibility, pricing.
- S03: Reservations, booking holds, reservation status.
- S04: Payments, commissions, refunds, payouts, ledger.
- S05: Coverage, contracts, acceptance, claims, compliance.
- S06: Inspections, pickup, return, mileage, toll evidence.
- S07: Messages, notifications, reviews, complaints.
- S08: Administrative policies, audit records, projections.

Cross-service references use stable identifiers.

Cross-service foreign keys are not used.

Referential integrity across services requires validated
interfaces, event processing, and reconciliation.

Sensitive documents use service-specific storage access
policies and authorized metadata references.

The final entity relationships, retention schedules,
database indexes, and migration plans require further design.

## Synchronous Communication

REST APIs support operations requiring immediate responses.

Examples include:

- Reservation Service verifying renter eligibility.
- Reservation Service verifying vehicle eligibility.
- Reservation Service checking coverage and agreements.
- Reservation Service coordinating payment authorization.
- Rental Operations Service validating reservation status.
- Communication Service validating review eligibility.

Network requests require explicit timeouts.

Retries must be bounded and safe for the operation.

Circuit breakers and failure isolation reduce the impact
of unavailable services.

Every service must enforce its own authorization rules.

The API Gateway is not the only security boundary.

## Asynchronous Communication

The event broker supports business events that do not
require immediate synchronous responses.

Proposed events include:

- UserVerified
- UserSuspended
- VehicleApproved
- VehicleEligibilityChanged
- VehiclePricingUpdated
- ReservationHeld
- ReservationConfirmed
- ReservationCancelled
- PaymentAuthorized
- PaymentCaptured
- PaymentFailed
- RefundCompleted
- CoverageVerified
- CoverageInvalidated
- RentalStarted
- RentalCompleted
- IncidentReported
- OwnerPayoutCompleted

Events include unique identifiers, event types, schema
versions, timestamps, and correlation identifiers.

Sensitive personal information must not be included
unnecessarily in event payloads.

Consumers must tolerate duplicate deliveries.

Event ordering must be handled explicitly where required.

## Distributed Reservation Workflow

The Reservation Service acts as the saga orchestrator
for booking confirmation.

A proposed workflow is:

1. Validate the renter and vehicle.
2. Create a transactional temporary reservation hold.
3. Verify required coverage and contract acceptance.
4. Persist the booking workflow state.
5. Request payment authorization with an idempotency key.
6. Validate the authoritative payment outcome.
7. Revalidate applicable booking eligibility conditions.
8. Confirm the reservation using a local transaction.
9. Complete payment capture according to approved policies.
10. Publish the reservation confirmation event.

The precise authorization and capture sequence depends
on the selected payment provider and insurance arrangements.

A reservation must not become usable until all mandatory
financial, insurance, and compliance conditions are satisfied.

If a step fails, the saga must execute appropriate
compensating actions.

Compensating actions may include releasing a booking hold,
voiding a payment authorization, or initiating a refund.

Unknown payment outcomes require reconciliation rather
than blindly repeating the payment request.

A saga is not a distributed ACID transaction.

## Reservation Integrity

The Reservation Service is the authoritative owner of
reservation time intervals and booking holds.

PostgreSQL exclusion constraints and local transactions
are proposed to prevent overlapping active reservations.

Half-open time intervals support adjacent bookings,
subject to required preparation and cleaning buffers.

Temporary holds have explicit expiration timestamps.

Expired holds must be released through controlled
transactions.

Reservation extensions must satisfy the same availability,
coverage, and financial validation requirements.

Search caches and replicated projections must never
override authoritative reservation constraints.

Concurrent changes to eligibility and coverage require
versioned validation, invalidation handling, and
appropriate rechecks before vehicle handover.

## Financial Integrity

The Payments and Commissions Service owns the financial
ledger and payment lifecycle.

Every financial operation uses persistent idempotency
controls.

Provider webhook signatures must be verified.

Duplicate provider events must not create duplicate
financial effects.

Historical commission and pricing terms must remain
associated with their original reservations.

Payment processing, refunds, chargebacks, and payouts
must be reconciled against provider records.

Financial events must be auditable and traceable to
their originating reservation.

Owner payouts follow approved settlement, refund,
dispute, and claims policies.

No final commission rate or provider has been selected.

## Transactional Outbox and Inbox

Each service that publishes business events should use
a transactional outbox pattern.

Business changes and their corresponding outbox records
are written within the same local database transaction.

A background publisher delivers pending outbox events
to the event broker.

A crash between publication and acknowledgment may
cause duplicate delivery.

Consumers therefore use persistent inbox records or
equivalent idempotency mechanisms.

Consumer event records and local business changes
must be committed atomically when applicable.

The design targets reliable at-least-once delivery
with idempotent business effects.

Exactly-once delivery across the distributed system
is not assumed.

Failed events require controlled retries, dead letter
handling, monitoring, and reconciliation.

## Security and Privacy

- Enforce HTTPS for public API communication.
- Authenticate service-to-service communication.
- Apply least-privilege service identities.
- Validate resource-level authorization in each service.
- Require multi-factor authentication for privileged users.
- Encrypt sensitive data in transit and at rest.
- Use separate database credentials for each service.
- Store secrets outside source code.
- Restrict identity and insurance document access.
- Use provider-managed payment tokenization.
- Verify external webhook signatures.
- Apply rate limiting and abuse prevention.
- Prevent sensitive personal information from entering logs.
- Maintain traceable administrative and financial records.
- Define legally appropriate retention and deletion policies.
- Follow applicable PCI DSS requirements and OWASP guidance.

Distributed services increase the number of network
interfaces and security boundaries that must be protected.

## Puerto Rico Compliance Considerations

The architecture preserves the compliance capabilities
identified in app_concept.md and monolith_description.md.

Relevant preliminary research references include:

- Puerto Rico Vehicle and Traffic Law, Act 22-2000,
  particularly Articles 18.01 and 18.02.
- Puerto Rico Public Service Law, Act 109-1962.
- Applicable NTSP vehicle rental regulations.
- Puerto Rico compulsory automobile liability insurance
  legislation, Act 253-1995.
- Puerto Rico Electronic Transactions Act, Act 148-2006.
- House Resolution 112 of 2025 and related research.
- Applicable consumer protection, privacy, and tax rules.

The services must collectively preserve authorized
driver and vehicle records, coverage verification,
versioned agreements, financial records, incident
documentation, and regulatory audit capabilities.

Distributed data ownership must not prevent the platform
from producing complete and authorized regulatory records.

The current applicability of legal requirements to
peer-to-peer vehicle rentals must be confirmed with
qualified Puerto Rico professionals and authorities.

This architecture does not establish operating
authorization, insurance coverage, or legal compliance.

Commercial activation remains prohibited until the
launch preconditions in app_concept.md are satisfied.

## Localization

The platform initially serves Puerto Rico.

The application supports Spanish and English, USD,
Puerto Rico municipalities and address formats,
and the America/Puerto_Rico time zone.

Authoritative timestamps are stored in UTC.

User interfaces display appropriate localized times,
prices, and translated content.

Hurricane disruptions and limited network connectivity
require documented operational and recovery procedures.

## Scalability and Availability

The initial engineering targets remain:

- 10,000 registered users.
- 1,000 active vehicle listings.
- 500 concurrent active users.
- 100 concurrent booking requests.
- Search response time below 2 seconds at the 95th percentile.
- Target production availability of 99.9 percent monthly.

These are proposed targets and require performance testing.

Individual services can scale according to their demand.

The Search and Reservations Service may require more
capacity during high-demand travel periods.

Communication workers can scale independently during
notification peaks.

Financial services must prioritize correctness and
reconciliation over unrestricted throughput.

The event broker, API Gateway, and database infrastructure
require appropriate redundancy and recovery capabilities.

Individual service availability does not automatically
guarantee end-to-end application availability.

## Failure Handling and Recovery

- Identity unavailable: Block operations requiring
  authoritative new identity verification.

- Vehicle Service unavailable: Prevent new confirmations
  when required vehicle eligibility cannot be validated.

- Reservation Service unavailable: Reject authoritative
  booking changes until service recovery.

- Payment provider unavailable: Preserve recoverable
  payment states and reconcile unknown outcomes.

- Insurance provider unavailable: Do not confirm rentals
  without authoritative evidence of required coverage.

- Communication Service unavailable: Preserve retryable
  notification events without reversing valid bookings.

- Event broker unavailable: Retain committed outbox
  records for publication after recovery.

- Duplicate events: Use persistent idempotency controls.

- Invalid events: Isolate failed messages for investigation
  through controlled dead letter handling.

- Database unavailable: Suspend affected authoritative
  operations until reliable access is restored.

- Hurricane or power outage: Activate documented
  emergency, recovery, and customer communication plans.

Recovery time and recovery point objectives require
business impact analysis and restoration testing.

## Observability

Each service exposes appropriate health checks and
operational metrics.

Centralized logging records service names, request
identifiers, and correlation identifiers.

Distributed tracing connects requests across services.

Monitoring must identify:

- API latency and error rates.
- Reservation conflicts and failed booking workflows.
- Payment failures and reconciliation discrepancies.
- Event processing delays and queue depth.
- Failed messages and repeated retries.
- Database performance and resource utilization.
- Authentication and authorization failures.

Sensitive identity and payment information must not
be exposed through operational telemetry.

## Proposed Technology Stack

- Frontend: React and TypeScript.
- Services: Python, Django, and Django REST Framework.
- API Gateway: Kong or equivalent.
- Databases: PostgreSQL.
- Event broker: RabbitMQ.
- Background processing: Celery where appropriate.
- Optional caching: Redis.
- Object storage: S3-compatible private storage.
- Containers: Docker.
- Local orchestration: Docker Compose.
- Production orchestration: Managed containers or
  Kubernetes when justified.
- Distributed tracing: OpenTelemetry.
- Monitoring: Prometheus and Grafana.
- API documentation: OpenAPI.
- Event documentation: AsyncAPI.

The technology stack and infrastructure providers
remain proposals and have not been finalized.

## Advantages

- Independent service deployments.
- Independent scaling of business domains.
- Explicit service and data ownership.
- Potential isolation of non-critical service failures.
- Greater flexibility for specialized development teams.
- Independent technology evolution where justified.
- Smaller deployment scope for individual service changes.

## Disadvantages

- Increased infrastructure and operational costs.
- Distributed transaction complexity.
- Network latency and partial failure scenarios.
- Event ordering and duplicate delivery challenges.
- More complex security and access management.
- Increased testing and deployment requirements.
- More difficult cross-service reporting.
- Greater monitoring and disaster recovery complexity.
- Eventual consistency between service-owned databases.

## Architecture Decision Status

The microservices architecture is an alternative candidate
for the CarShare Connect application.

The final architecture must be selected after comparing
both candidates against identical business requirements.

The comparison must consider development cost, operational
complexity, financial integrity, security, scalability,
availability, maintainability, and team capacity.

No insurance, payment, identity, or hosting provider
has been finalized.

## AI-Assisted Design Process

AI assistance was used to decompose the existing modular
monolith into independently deployable services, generate
the Mermaid diagram, define data ownership, describe
service interactions, and identify distributed-system risks.

The architecture preserves all twelve application feature
groups established in app_concept.md.

The proposed design requires human review, technical
validation, regulatory confirmation, and implementation
testing before commercial use.
