# UI Concept - CarShare Connect

## Purpose

CarShare Connect is a proposed peer-to-peer vehicle rental
marketplace dedicated to Puerto Rico.

The application connects independent vehicle owners who
want to earn income from their personal vehicles with
verified renters who need temporary transportation.

The platform does not own a vehicle fleet. Its proposed
business model generates revenue through configurable
commissions on eligible rental transactions.

The user interface must simplify vehicle discovery,
identity verification, reservations, payments, rental
agreements, vehicle pickup, return, and customer support.

The application aims to provide a trustworthy, accessible,
transparent, and convenient rental experience for Puerto
Rico residents and visitors.

### User Experience Goals

- Make vehicle discovery simple and intuitive.
- Reduce unnecessary booking friction.
- Clearly communicate vehicle availability.
- Display rental prices, taxes, and applicable fees.
- Explain insurance coverage and rental conditions.
- Provide clear verification and reservation statuses.
- Help vehicle owners manage listings and earnings.
- Support secure and documented rental transactions.
- Provide accessible customer assistance.
- Prevent misleading prices and deceptive design patterns.

### Platform and Design Requirements

- Responsive mobile-first web application.
- Future iOS and Android applications.
- Spanish and English language support.
- United States dollar currency formatting.
- Puerto Rico municipalities and address formats.
- Local time display using America/Puerto_Rico.
- Accessible navigation and readable typography.
- WCAG 2.2 AA accessibility design target.
- Consistent visual components and interaction patterns.
- Clear loading, empty, error, and success states.
- Secure handling of personal and financial information.
- Limited-connectivity support for inspection drafts.

### Design Direction

The proposed visual direction emphasizes trust, mobility,
simplicity, professionalism, and Puerto Rico identity.

The interface should use clear information hierarchy,
generous spacing, realistic vehicle photography,
accessible typography, and recognizable icons.

The final brand name, logo, color palette, typography,
and component library remain subject to design review.

Existing vehicle rental and transportation marketplaces
may be studied for usability patterns without copying
their proprietary branding or interface assets.

## Users

### Renters

Puerto Rico residents and visitors seeking temporary
access to independently owned rental vehicles.

Their primary needs include:

- Finding vehicles near a preferred pickup location.
- Comparing prices, availability, and vehicle features.
- Understanding insurance and rental conditions.
- Completing identity and driver's license verification.
- Reserving vehicles securely.
- Managing active and upcoming rentals.
- Completing pickup and return inspections.
- Accessing assistance and rental records.

### Vehicle Owners

Independent vehicle owners who want to generate income
by making eligible vehicles available for rental.

Their primary needs include:

- Registering and verifying their accounts.
- Submitting vehicle ownership and eligibility documents.
- Creating and managing vehicle listings.
- Uploading vehicle photographs.
- Managing availability and rental prices.
- Reviewing reservations and rental activity.
- Tracking earnings, commissions, and payouts.
- Documenting vehicle condition and incidents.
- Accessing insurance and claims assistance.

### Platform Administrators

Authorized personnel responsible for marketplace
operations, account management, security, and oversight.

Their primary needs include:

- Reviewing user verification records.
- Approving or rejecting vehicle listings.
- Managing marketplace policies.
- Monitoring reservations and operational activity.
- Reviewing financial reconciliation records.
- Managing authorized compliance workflows.
- Investigating suspicious activity.
- Accessing protected audit records.

### Customer Support and Claims Personnel

Authorized personnel responsible for assisting renters
and owners with operational problems and incidents.

Their primary needs include:

- Reviewing assigned support requests.
- Accessing authorized reservation information.
- Assisting with cancellations and disputes.
- Reviewing inspection evidence.
- Coordinating incident and claims workflows.
- Communicating with renters and vehicle owners.
- Tracking case resolution and escalation.

Access to sensitive information must be restricted
according to each user's role and responsibilities.

## Core Screens

### Public Marketplace

#### UI-01 - Homepage

Requirements: CF-03, CF-12.

- Location and municipality search.
- Pickup and return date selection.
- Featured eligible vehicles.
- Explanation of how the marketplace works.
- Renter and vehicle owner entry points.
- Language selection.
- Trust and safety information.

#### UI-02 - Search Results

Requirements: CF-02, CF-03, CF-04.

- Vehicle listing cards.
- Vehicle photographs and descriptions.
- Rental price information.
- Availability indicators.
- Location and vehicle category filters.
- Sorting options.
- Verified review summaries.
- Optional map-based discovery.

#### UI-03 - Vehicle Details

Requirements: CF-02, CF-03, CF-06, CF-07, CF-10.

- Vehicle image gallery.
- Vehicle specifications and features.
- Owner profile and verified reviews.
- Pickup and return information.
- Rental price breakdown.
- Applicable coverage information.
- Rental conditions and restrictions.
- Reservation entry point.

### Account and Verification

#### UI-04 - Registration and Login

Requirements: CF-01.

- Account registration.
- Secure authentication.
- Password recovery.
- Renter and vehicle owner onboarding.
- Language preferences.
- Required privacy and consent notices.

#### UI-05 - Identity Verification

Requirements: CF-01, CF-07.

- Identity verification instructions.
- Driver's license submission.
- Verification progress and status.
- Secure document upload.
- Rejection explanations and recovery instructions.
- Customer support access.

### Renter Interface

#### UI-06 - Renter Dashboard

Requirements: CF-04, CF-08, CF-09.

- Upcoming reservations.
- Active rentals.
- Rental history.
- Verification status.
- Important notifications.
- Required customer actions.

#### UI-07 - Reservation Checkout

Requirements: CF-04, CF-05, CF-06, CF-07.

- Selected vehicle and rental period.
- Pickup and return arrangements.
- Itemized rental price.
- Applicable taxes and fees.
- Insurance or protection information.
- Cancellation and refund conditions.
- Versioned rental agreements.
- Secure payment authorization.
- Final booking status.

#### UI-08 - Reservation Details

Requirements: CF-04, CF-05, CF-07, CF-09.

- Reservation reference and status.
- Vehicle and rental period information.
- Pickup and return instructions.
- Payment and receipt information.
- Accepted rental agreements.
- Authorized cancellation or extension requests.
- Secure communication and support.

#### UI-09 - Pickup and Return Inspection

Requirements: CF-08, CF-12.

- Vehicle condition checklist.
- Guided photographic evidence collection.
- Mileage and fuel or battery level recording.
- Existing damage documentation.
- Pickup and return confirmation.
- Inspection submission status.
- Recoverable local drafts during connectivity loss.

#### UI-10 - Active Rental

Requirements: CF-06, CF-08, CF-09, CF-12.

- Rental countdown and return information.
- Owner communication.
- Authorized extension requests.
- Roadside assistance information.
- Incident reporting.
- Insurance and emergency instructions.
- Weather-related operational notices when applicable.

### Vehicle Owner Interface

#### UI-11 - Owner Dashboard

Requirements: CF-02, CF-04, CF-05, CF-08.

- Active vehicle listings.
- Upcoming reservations.
- Current rental activity.
- Estimated and settled earnings.
- Vehicle eligibility status.
- Required owner actions.

#### UI-12 - Vehicle Registration and Listing

Requirements: CF-02, CF-06, CF-07.

- Vehicle information form.
- Ownership and registration documentation.
- Inspection and eligibility information.
- Vehicle photographs.
- Rental price configuration.
- Pickup location configuration.
- Listing preview.
- Approval status.

#### UI-13 - Availability and Pricing

Requirements: CF-02, CF-03, CF-04.

- Interactive availability calendar.
- Blocked and reserved dates.
- Daily rental price configuration.
- Preparation and cleaning intervals.
- Availability conflict feedback.
- Reservation management.

#### UI-14 - Earnings and Payouts

Requirements: CF-05.

- Gross rental earnings.
- Itemized platform commissions.
- Applicable adjustments and fees.
- Pending and completed payouts.
- Refund and dispute-related adjustments.
- Transaction history.
- Downloadable financial summaries.

Financial values must distinguish estimates from
settled transactions and must not imply guaranteed
owner earnings.

### Shared Account and Support Screens

#### UI-15 - Messages and Notifications

Requirements: CF-09.

- Reservation-related conversations.
- System notifications.
- Unread message indicators.
- Notification preferences.
- Secure communication controls.
- Reporting and moderation options.

#### UI-16 - Reviews and Ratings

Requirements: CF-10.

- Verified completed-rental reviews.
- Vehicle and rental experience ratings.
- Review submission.
- Review history.
- Reporting inappropriate content.

#### UI-17 - Help, Incidents, and Claims

Requirements: CF-06, CF-08, CF-09, CF-10.

- Frequently asked questions.
- Customer support requests.
- Incident reporting.
- Authorized evidence submission.
- Claim and dispute status.
- Emergency contact information.
- Case resolution updates.

#### UI-18 - Account Settings

Requirements: CF-01, CF-07, CF-09.

- Profile management.
- Security settings.
- Language preferences.
- Accessibility preferences.
- Notification preferences.
- Privacy and consent management.
- Account management requests.

### Administration and Support Interface

#### UI-19 - Administration Dashboard

Requirements: CF-11.

- Marketplace operational overview.
- Pending user and vehicle approvals.
- Reservation activity.
- Financial reconciliation indicators.
- Support and claims activity.
- Compliance alerts.
- Operational metrics.

#### UI-20 - Verification and Vehicle Approvals

Requirements: CF-01, CF-02, CF-07, CF-11.

- Authorized verification queues.
- Restricted document review.
- Vehicle eligibility review.
- Approval and rejection controls.
- Required decision explanations.
- Administrative action history.

#### UI-21 - Financial Administration

Requirements: CF-05, CF-11.

- Transaction and settlement records.
- Commission policy management.
- Refund and chargeback workflows.
- Owner payout reconciliation.
- Financial discrepancy indicators.
- Authorized financial reporting.

#### UI-22 - Compliance, Claims, and Audit

Requirements: CF-06, CF-07, CF-08, CF-11.

- Authorized regulatory records.
- Insurance and coverage information.
- Accepted agreement versions.
- Incident and claims management.
- Dispute resolution workflows.
- Administrative audit records.
- Restricted reporting and export capabilities.

### Responsive Interface Behavior

Mobile layouts prioritize search, booking, messaging,
pickup, return, and incident reporting.

Tablet layouts support expanded navigation, calendars,
vehicle management, and split-view information.

Desktop layouts support detailed owner dashboards,
administrative workflows, reporting, and data tables.

Proposed responsive breakpoints:

- Mobile: 320px to 767px.
- Tablet: 768px to 1023px.
- Desktop: 1024px and above.
- Large desktop: 1440px and above.

Interactive controls should target at least 44 by 44
CSS pixels where practical.

The interface must support keyboard navigation,
visible focus indicators, accessible form labels,
screen reader compatibility, reduced motion, and
appropriate text contrast.

### Interface States

All relevant screens must consider:

- Default state.
- Loading state.
- Empty state.
- Success state.
- Validation error state.
- Service unavailable state.
- Restricted access state.
- Limited-connectivity state.

Critical financial, verification, and reservation
operations must display their authoritative status.

An interface must not report a successful booking,
payment, or verification before confirmation from
the responsible backend system.

## Actions

### Renter Actions

- Register and authenticate an account.
- Complete identity and driver's license verification.
- Search vehicles by location and rental dates.
- Filter and compare eligible vehicles.
- Review vehicle details and rental conditions.
- Review itemized rental prices.
- Review insurance and protection information.
- Accept the applicable rental agreement.
- Submit a reservation and authorize payment.
- View booking confirmation and receipts.
- Request cancellation or reservation extension.
- Communicate with the vehicle owner.
- Complete pickup and return inspections.
- Report accidents, damage, or operational incidents.
- Submit eligible reviews.
- Contact customer support.

### Vehicle Owner Actions

- Register and authenticate an account.
- Complete required owner verification.
- Register an eligible vehicle.
- Submit required vehicle documentation.
- Create and edit vehicle listings.
- Upload vehicle photographs.
- Configure rental prices.
- Manage vehicle availability.
- Review reservation information.
- Coordinate authorized pickup and return arrangements.
- Complete vehicle condition inspections.
- Review earnings and platform commissions.
- Track payout and settlement status.
- Report vehicle damage or rental incidents.
- Request customer support.

### Administrator Actions

- Authenticate using privileged access controls.
- Review authorized user verification records.
- Approve or reject eligible vehicle listings.
- Suspend accounts or listings when authorized.
- Manage marketplace policies.
- Review reservation and operational records.
- Configure versioned commission policies.
- Review financial reconciliation discrepancies.
- Monitor compliance and insurance workflows.
- Investigate authorized incidents and disputes.
- Generate permitted reports.
- Review protected audit records.

### Customer Support and Claims Actions

- Review assigned customer support requests.
- Communicate with renters and vehicle owners.
- Review authorized reservation records.
- Assist with eligible cancellations and disputes.
- Review authorized inspection evidence.
- Coordinate insurance and claims workflows.
- Escalate unresolved cases.
- Record case decisions and resolution status.

### Critical Interaction Rules

- Prevent duplicate reservation submissions.
- Clearly distinguish pending and confirmed bookings.
- Display complete applicable pricing before payment.
- Require explicit acceptance of rental agreements.
- Prevent unauthorized access to personal information.
- Preserve user input when recoverable errors occur.
- Provide clear explanations and recovery actions.
- Require confirmation for destructive operations.
- Prevent unauthorized financial and administrative actions.
- Never imply insurance coverage without confirmation.
- Never display unverified reviews as verified reviews.
- Support accessible alternatives to gesture-only controls.

### Usability Evaluation Criteria

The interface will be evaluated using Nielsen Norman
Group's ten usability heuristics:

1. Visibility of system status.
2. Match between system and the real world.
3. User control and freedom.
4. Consistency and standards.
5. Error prevention.
6. Recognition rather than recall.
7. Flexibility and efficiency of use.
8. Aesthetic and minimalist design.
9. Help users recognize, diagnose, and recover from errors.
10. Help and documentation.

Proposed usability testing scenarios include searching
for a vehicle, understanding the total rental price,
completing a reservation, registering a vehicle,
managing availability, and reporting an incident.

Actual usability and accessibility compliance require
testing with representative users and implemented
interfaces.

### Architecture Alignment

The UI concept preserves the twelve core feature groups
defined in the Architecture Blueprint Assistant module.

- CF-01: User Management and Identity Verification.
- CF-02: Vehicle Listing and Eligibility.
- CF-03: Search and Discovery.
- CF-04: Reservation Management.
- CF-05: Payments and Commission Management.
- CF-06: Insurance and Protection.
- CF-07: Rental Agreements and Compliance.
- CF-08: Vehicle Pickup and Return.
- CF-09: Communication and Notifications.
- CF-10: Ratings and Customer Trust.
- CF-11: Administration and Operations.
- CF-12: Puerto Rico Transportation Support.

The UI is compatible with both previously proposed
architecture candidates.

The modular monolith remains the preliminary preferred
architecture for the initial commercial MVP.

### Design References

- Holberton UI Mockup - Design System and Interface Prompts.
- Holberton TaskMaster application concept.
- Uizard: https://uizard.io/
- Figma: https://www.figma.com/
- Locofy: https://www.locofy.ai/
- Nielsen Norman Group:
  https://www.nngroup.com/articles/ten-usability-heuristics/
- Mobbin: https://mobbin.com/
- Dribbble: https://dribbble.com/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Turo: https://turo.com/
- Uber: https://www.uber.com/pr/en/

### Commercial Development Constraints

This document defines a proposed user interface concept,
not a commercially operational rental platform.

The final brand identity, visual design, commission
structure, insurance arrangements, payment provider,
rental agreements, and regulatory requirements remain
subject to approval and validation.

Commercial launch requires confirmation of applicable
Puerto Rico legal, insurance, tax, consumer protection,
privacy, and operating authorization requirements.

Mockups must not represent proposed coverage, approvals,
financial terms, or regulatory status as established facts.
