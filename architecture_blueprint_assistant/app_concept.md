# Application Concept – CarShare Connect

## Application

CarShare Connect is a proposed peer-to-peer vehicle rental
marketplace dedicated to Puerto Rico.

The platform allows independent vehicle owners to generate
income by renting their personal vehicles to verified renters.
Customers can search, compare, reserve, and rent available
vehicles through a secure digital platform.

Unlike traditional car rental companies, the platform does
not own the rental fleet. It facilitates transactions between
vehicle owners and renters and generates revenue through a
configurable commission on rental transactions.

The application aims to provide convenient transportation
options for Puerto Rico residents and visitors while creating
additional income opportunities for local vehicle owners.

The platform will prioritize safety, transparency, regulatory
compliance, financial accountability, and customer trust.

CarShare Connect is a temporary working name.

## Core Features

### CF-01: User Management and Identity Verification

- User registration and secure authentication.
- Separate owner, renter, support, and administrator roles.
- Identity and driver's license verification.
- Driver eligibility and additional driver verification.
- Account suspension and fraud prevention.
- Multi-factor authentication for privileged accounts.

### CF-02: Vehicle Listing and Eligibility

- Vehicle listings with photographs and descriptions.
- Vehicle identification number and license plate records.
- Ownership and authorization verification.
- Registration, inspection, and maintenance records.
- Rental-period insurance eligibility verification.
- Vehicle recall and safety status management.
- Owner-defined pricing and availability calendars.

### CF-03: Search and Discovery

- Search vehicles by location and rental dates.
- Filter by price, vehicle type, capacity, and availability.
- Support Puerto Rico municipalities and delivery locations.
- Display vehicle details and transparent rental pricing.
- Support Spanish and English interfaces.

### CF-04: Reservation Management

- Create, confirm, modify, and cancel reservations.
- Prevent overlapping reservations for the same vehicle.
- Support temporary reservation holds during checkout.
- Manage rental extensions and late vehicle returns.
- Track pickup, active rental, and return status.
- Notify participants of reservation changes.

### CF-05: Payments and Commission Management

- Integrate with a marketplace payment processor.
- Calculate rental charges and platform commissions.
- Record applicable taxes, fees, discounts, and adjustments.
- Preserve the commission rate agreed to at booking.
- Process owner payouts, refunds, and chargebacks.
- Maintain auditable financial transaction records.
- Reconcile internal records with payment provider records.

### CF-06: Insurance and Protection

- Verify approved insurance coverage for rental periods.
- Prevent bookings when required coverage is unavailable.
- Record coverage terms, limits, and applicable exclusions.
- Support accident reporting and damage claims.
- Track insurance-related documents and claim status.
- Suspend vehicles that no longer meet coverage requirements.

### CF-07: Rental Agreements and Compliance

- Present applicable rental agreements before confirmation.
- Support electronic signatures and affirmative consent.
- Preserve accepted agreement versions and timestamps.
- Provide downloadable copies of accepted agreements.
- Maintain required rental and driver records securely.
- Support authorized regulatory inspections and audit requests.

### CF-08: Vehicle Pickup and Return

- Coordinate approved pickup and delivery locations.
- Record pickup and return dates and times.
- Capture vehicle condition photographs.
- Record mileage and fuel or battery levels.
- Document existing and newly reported vehicle damage.
- Confirm vehicle handover and return.

### CF-09: Communication and Notifications

- Provide secure owner-renter messaging.
- Send reservation confirmations and reminders.
- Notify users of payment and rental status changes.
- Support emergency and customer support communication.
- Provide bilingual notifications.

### CF-10: Ratings and Customer Trust

- Allow verified participants to review completed rentals.
- Display vehicle and owner ratings.
- Prevent reviews from unrelated users.
- Provide reporting and moderation mechanisms.
- Support customer complaints and dispute resolution.

### CF-11: Administration and Operations

- Manage users, vehicles, reservations, and disputes.
- Review verification and insurance eligibility.
- Configure commission rates and business policies.
- Monitor financial transactions and owner payouts.
- Maintain administrative audit logs.
- Generate operational and compliance reports.

### CF-12: Puerto Rico Transportation Support

- Support authorized vehicle delivery and pickup locations.
- Record toll charges and reimbursement requests.
- Support Puerto Rico address and municipality formats.
- Provide hurricane and emergency cancellation workflows.
- Support incident reporting and roadside assistance coordination.
- Restrict vehicle usage according to approved rental policies.

## Users

### Vehicle Owners

Individuals who want to earn additional income by renting
vehicles they own or are legally authorized to offer.

Needs:

- Simple vehicle registration and listing management.
- Control over pricing and rental availability.
- Reliable payments and transparent commission calculations.
- Appropriate insurance and damage protection.
- Secure communication and dispute resolution.

### Renters

Puerto Rico residents and visitors who need temporary access
to a vehicle without purchasing or owning one.

Needs:

- Convenient vehicle search and reservation.
- Transparent pricing and rental conditions.
- Safe, verified, and appropriately insured vehicles.
- Secure payments and clear cancellation policies.
- Reliable pickup, return, and customer support.

### Platform Administrators

Authorized personnel responsible for operating and maintaining
the marketplace.

Needs:

- User and vehicle management.
- Financial and operational reporting.
- Fraud prevention and account moderation.
- Compliance monitoring and administrative audit records.
- Configurable marketplace policies.

### Customer Support and Claims Personnel

Authorized personnel responsible for assisting customers,
resolving disputes, and coordinating incident reports.

Needs:

- Controlled access to relevant rental records.
- Access to reservation and payment status.
- Vehicle condition and incident documentation.
- Dispute and claims management workflows.
- Communication and escalation tools.

### External Service Providers

Authorized payment, identity verification, insurance,
mapping, and communication service providers.

Needs:

- Secure and documented integration interfaces.
- Controlled access to necessary information.
- Reliable transaction and event notifications.
- Error handling and reconciliation mechanisms.

## Constraints

### Scalability

The following figures are proposed engineering targets,
not current usage statistics or business forecasts.

Initial MVP design targets:

- Support 10,000 registered users.
- Support 1,000 active vehicle listings.
- Support 500 concurrent active users.
- Support 100 concurrent booking requests.
- Prevent conflicting confirmed reservations.

Long-term scalability targets:

- Support 100,000 registered users.
- Support 10,000 active vehicle listings.
- Support 5,000 concurrent active users.
- Scale application resources according to demand.
- Support growth without requiring a complete system redesign.

Performance and reliability targets:

- Achieve a 95th-percentile response time below 2 seconds
  for normal vehicle search and availability requests.
- Target 99.9 percent monthly production availability.
- Measure external provider delays separately.
- Preserve booking and financial data integrity during failures.
- Validate capacity targets through load and reliability testing.

### Compliance

The platform must be designed around applicable Puerto Rico
and United States legal and regulatory requirements.

Relevant legal and regulatory references include:

- Puerto Rico Vehicle and Traffic Law, Act 22-2000,
  particularly Articles 18.01 and 18.02.
- Puerto Rico Public Service Law, Act 109-1962, as amended.
- NTSP regulatory requirements concerning vehicle rentals.
- Puerto Rico compulsory automobile liability insurance
  legislation, Act 253-1995, as amended.
- Puerto Rico Electronic Transactions Act, Act 148-2006.
- Applicable Puerto Rico consumer protection requirements.
- Applicable Puerto Rico and federal tax obligations.
- Applicable privacy and data breach notification requirements.
- Applicable federal vehicle safety and recall requirements.

The applicability of each requirement to a peer-to-peer
marketplace must be confirmed before commercial operation.

The platform must support:

- Driver eligibility verification before vehicle rental.
- Vehicle ownership and rental authorization verification.
- Approved rental-period insurance coverage.
- Secure rental records containing required driver and vehicle
  information, including license plate, driver's license number,
  renter name, address, and license issuing jurisdiction.
- Electronic agreement acceptance and version history.
- Transparent disclosure of charges and cancellation terms.
- Tax reporting and auditable financial records.
- Authorized access to records required by regulators.

House Resolution 112 of 2025 and its partial legislative
report identify regulatory and insurance concerns involving
peer-to-peer vehicle rental platforms in Puerto Rico.

The resolution and report are research references, not
independent operating licenses or binding authorization
for this proposed platform.

Commercial launch requires confirmation of applicable
licenses, permits, insurance arrangements, tax obligations,
and legal agreements.

### Security and Privacy

- Encrypt sensitive information in transit and at rest.
- Apply role-based access control and least privilege.
- Require multi-factor authentication for administrators.
- Use secure payment provider tokenization.
- Do not store raw payment card numbers or security codes.
- Restrict access to identity and driver's license information.
- Minimize collection and retention of personal information.
- Define legally appropriate data retention policies.
- Maintain security and administrative audit records.
- Implement backup, recovery, and incident response procedures.
- Follow applicable PCI DSS requirements for payment processing.
- Use OWASP security guidance during implementation.

### Platforms

- Mobile-first responsive web application.
- Future native or cross-platform iOS and Android applications.
- Web-based administration and customer support dashboard.
- Accessible interfaces targeting WCAG 2.2 Level AA.
- Spanish and English language support.
- United States dollar currency.
- America/Puerto_Rico business time zone.
- Store system timestamps consistently using UTC.
- Support limited connectivity during vehicle inspections.
- Synchronize inspection records when connectivity returns.

Confirmed reservations and payment transactions require
authoritative server-side validation.

### Geographic and Operational Constraints

- Initial commercial operations are limited to Puerto Rico.
- Support Puerto Rico municipality and address formats.
- Airport pickup and delivery require applicable authorization.
- Vehicle ferry transportation requires approved policies.
- Support hurricane-related cancellations and disruptions.
- Design recovery procedures for power and network outages.
- Do not expose private vehicle locations unnecessarily.

### Financial Constraints

- Platform commissions must be configurable and versioned.
- Monetary amounts must use integer minor units or fixed-point
  decimal representations rather than binary floating point.
- Financial operations must support idempotency.
- Owner payouts must follow documented settlement policies.
- Refunds and chargebacks must be reconciled.
- Taxes must be calculated using validated jurisdictional rules.
- Payment processing must use an approved marketplace provider.

## Business Model

The marketplace earns revenue by retaining an agreed percentage
of eligible rental charges and distributing the remaining
amount to the vehicle owner.

The platform will not own the participating vehicle fleet.

A preliminary commission assumption of 20 percent will be used
for architecture examples and financial simulations only.

Example:

- Rental duration: 5 days.
- Daily rental rate: USD 60.00.
- Base rental amount: USD 300.00.
- Illustrative platform commission: USD 60.00.
- Illustrative owner gross share: USD 240.00.

The example excludes taxes, insurance, payment processing,
refunds, discounts, and other adjustments.

The final commission structure must be determined after
evaluating insurance costs, operating expenses, competition,
customer demand, and owner profitability.

The system must distinguish gross booking value, platform
revenue, owner earnings, taxes, insurance-related charges,
and operating costs.

Platform revenue must not be confused with net profit.

## MVP Scope

The initial minimum viable product will prioritize:

- User registration and identity verification.
- Vehicle registration and eligibility approval.
- Vehicle listings and availability search.
- Reservation management and double-booking prevention.
- Marketplace payments and commission accounting.
- Owner payout management.
- Approved rental-period insurance verification.
- Electronic rental agreements.
- Pickup and return inspections.
- Customer support and incident reporting.
- Administrative management and audit records.
- Responsive bilingual web access.

Advanced analytics, automated pricing, loyalty programs,
native mobile applications, and additional integrations
may be introduced after the initial release.

Safety, insurance, security, and legally required capabilities
must not be deferred merely to reduce MVP development costs.

## External Integrations

Potential integration categories include:

- Marketplace payment processing.
- Identity and driver's license verification.
- Insurance and claims management.
- Mapping and geolocation.
- Email, SMS, and push notifications.
- Vehicle safety and recall information.
- Toll management and reimbursement.
- Monitoring and incident management.

Providers will be selected after evaluating Puerto Rico
availability, regulatory requirements, pricing, reliability,
security, and contractual terms.

No external provider has been finalized.

## Architecture Considerations

Both monolithic and microservices architectures will be
evaluated against the same application requirements.

The comparison will consider:

- Development complexity.
- Deployment and infrastructure costs.
- Scalability and performance.
- Maintainability and operational complexity.
- Security and regulatory compliance.
- Reservation and payment data consistency.
- Fault isolation and disaster recovery.
- Integration reliability.
- Future migration and expansion requirements.

The final architecture will be selected after documenting
the advantages, disadvantages, and business trade-offs.

## Commercial Launch Preconditions

Before accepting real reservations or payments:

- Confirm the marketplace's regulatory classification with NTSP.
- Obtain all applicable business licenses and permits.
- Establish approved rental-period insurance arrangements.
- Confirm vehicle owner and renter eligibility requirements.
- Obtain legal review of platform and rental agreements.
- Confirm tax collection, reporting, and withholding obligations.
- Confirm marketplace payment and payout provider eligibility.
- Validate consumer protection and privacy requirements.
- Establish incident response and claims handling procedures.
- Complete security, financial, and operational testing.
- Establish legally appropriate data retention procedures.
- Confirm airport and other restricted-location permissions.

Until these conditions are satisfied, the application must
operate only as a development or authorized test environment.

## References

- Puerto Rico Vehicle and Traffic Law, Act 22-2000:
  https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/22-2000.pdf

- NTSP Regulatory Code:
  https://ntsp.pr.gov/Documents/C%C3%B3digo%20de%20Reglamentos%20Enmendado.pdf

- Puerto Rico House Resolution 112 of 2025:
  https://camara.registrok12.com/wp-content/uploads/2025/09/COED-21-de-agosto-de-2025.pdf

- Puerto Rico Electronic Transactions Act, Act 148-2006:
  https://www.lexjuris.com/lexlex/Leyes2006/lexl2006148.htm

- Turo Terms of Service:
  https://turo.com/us/en/policies/terms

- Uber Puerto Rico Legal Center:
  https://www.uber.com/pr/en/legal/

- OWASP:
  https://owasp.org/

- PCI Security Standards Council:
  https://www.pcisecuritystandards.org/

- Web Content Accessibility Guidelines:
  https://www.w3.org/TR/WCAG22/

## Assumptions and Open Decisions

- CarShare Connect is a temporary product name.
- The 20 percent commission is an illustrative assumption.
- Scalability and performance figures are proposed targets.
- The initial technology stack has not been selected.
- The final architecture has not been selected.
- Insurance providers and coverage terms remain undecided.
- Payment and identity verification providers remain undecided.
- Regulatory classification and operating authorization
  require confirmation.
- Applicable taxes and financial reporting rules require
  professional review.
- The final geographic rollout strategy remains undecided.

This document establishes the application concept and does
not represent legal approval, insurance coverage, or
authorization to begin commercial operations.
