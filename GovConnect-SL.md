# GovConnect SL

## Documentation Index

See: [docs/README.md](./docs/README.md)

---

## Product Requirements Document (PRD)

## Product Name (Working Title)

**GovConnect SL** – Multilingual Citizen Complaint & Transparency Platform

---

## 1. Background & Problem Statement

Across Sri Lanka’s government ecosystem—including government departments, public services, and private companies working with the government—there are frequent concerns about **illegal activities, corruption, fraud, negligence, and misuse of power**. Many citizens face serious difficulties because:

* There is no single, trusted digital platform to report issues
* Citizens fear retaliation or exposure of identity
* Complaints are not tracked transparently
* Follow‑ups and accountability are weak

As a result, **ground‑level problems rarely reach higher authorities in a structured and reliable manner**.

This product aims to solve that gap by providing a **secure, transparent, multilingual digital complaint management system** that directly connects citizens with authorized government officials.

---

## 2. Product Vision

> To empower Sri Lankan citizens to safely report issues and ensure government accountability through a transparent, multilingual, technology‑driven complaint management platform.

---

## 3. Goals & Objectives

### Primary Goals

* Enable citizens to submit complaints with supporting evidence (images, videos, audio recordings)
* Ensure complaints reach relevant higher‑level government officials
* Provide full status tracking and transparency for each complaint
* Reduce corruption, delays, and negligence in public and related private services

### Success Metrics (KPIs)

* Number of complaints submitted per month
* Average complaint resolution time
* Percentage of complaints resolved
* Admin response rate
* Citizen satisfaction score

---

## 4. Target Users

### 4.1 Citizens

* Sinhala, Tamil, and English speakers
* Mobile and web users across Sri Lanka

### 4.2 Government Officials (Admins)

* Ministry‑level administrators
* Department‑level officers
* Investigation, compliance, and regulatory officers

### 4.3 Super Admin (Central Authority)

* Presidential Secretariat
* Prime Minister’s Office
* Ministry of Digital Technology

---

## 5. Stakeholders (Sri Lankan Government Context)

### Primary Stakeholders

* **Ministry of Digital Technology & Enterprise Development**
* **Information and Communication Technology Agency (ICTA) of Sri Lanka**
* **Presidential Secretariat**
* **Prime Minister’s Office**

### Secondary Stakeholders

* Commission to Investigate Allegations of Bribery or Corruption (CIABOC)
* Auditor General’s Department
* Public Service Commission
* Law Enforcement Agencies

### External Stakeholders

* Citizens of Sri Lanka
* Media and civil oversight bodies (future transparency scope)

---

## 6. Complaint Categories

Users must select one of the following categories when submitting a complaint:

1. **Government‑Side Problems**

   * Corruption
   * Abuse of power
   * Delays or denial of public services

2. **Civilian / Public Problems**

   * Public infrastructure issues
   * Service delivery failures
   * Local authority issues

3. **Private Company Problems**

   * Fraud or cheating
   * Contract violations
   * Exploitation related to government projects or services

---

## 7. Language Support

The platform will fully support:

* Sinhala
* Tamil
* English

This includes:

* User interface
* Complaint content
* Admin responses
* Notifications

---

## 8. Functional Requirements

### 8.1 Citizen Application Features

#### Complaint Creation

* Select complaint category
* Select relevant department or organization (optional)
* Text‑based complaint submission (multilingual)
* Media uploads:

  * Images
  * Videos
  * Audio recordings
* Gallery access
* Camera and microphone access

#### Submission Options

* Anonymous complaint submission
* Registered user submission (future enhancement: NIC or phone verification)

#### Tracking & Updates

* Unique complaint ID generation
* Status tracking stages:

  * Submitted
  * Under Review
  * Assigned
  * Action Taken
  * Resolved / Closed

#### Notifications

* In‑app notifications
* Push notifications
* Email/SMS (optional)

---

### 8.2 Admin Panel (Government Officials)

#### Complaint Dashboard

* View all complaints assigned to the admin’s department
* Filter and search by:

  * Category
  * Department
  * Location
  * Date range
  * Priority level

#### Priority & Escalation Management

* Assign priority levels:

  * Low
  * Medium
  * High
  * Critical
* Identify repeated or duplicate complaints
* Automatically escalate priority based on complaint volume or severity

#### Complaint Handling

* Assign complaints to responsible officers
* Add internal notes (visible only to admins)
* Request additional information from the complainant
* Send official responses to citizens

#### Status Management

* Every action taken must update the complaint status
* Full action history and audit trail must be maintained

---

### 8.3 Super Admin Features

* Admin and department user management
* Department onboarding and configuration
* SLA and resolution‑time configuration
* Escalation rule management
* System‑wide analytics and reporting

---

## 9. Non‑Functional Requirements

* High availability (target 99.9% uptime)
* Secure and scalable media storage
* Data encryption at rest and in transit
* Role‑based access control (RBAC)
* Tamper‑proof audit logs
* Scalable to national‑level usage

---

## 10. Architecture Decision

### Why Microservices Architecture?

* Independent scaling of core services (complaints, media, notifications)
* Better fault isolation and system resilience
* Easier integration with existing and future government systems
* Supports future expansion such as AI‑based analysis and public dashboards

### Why Java?

* Mature and stable ecosystem widely trusted in enterprise and government systems
* Strong security frameworks and libraries
* Excellent support for microservices via Spring Boot and Spring Cloud
* Long‑term maintainability and performance

---

## 11. Proposed Technology Stack

### Backend

* **Java 17**
* **Spring Boot** (Microservices architecture)
* **Spring Cloud** (Config Server, Service Discovery, API Gateway)
* **Spring Security with OAuth2 / JWT**

### Microservices Breakdown

1. **Authentication Service**

   * User authentication and authorization
   * Role and permission management

2. **Complaint Management Service**

   * Complaint creation, updates, and status handling

3. **Media Management Service**

   * Image, video, and audio uploads
   * Media validation, compression, and secure storage

4. **Notification Service**

   * Push notifications
   * Email and SMS alerts

5. **Admin Management Service**

   * Complaint assignment
   * Priority and escalation logic

6. **Audit & Logging Service**

   * Immutable logs for compliance and transparency

---

### Databases

* **PostgreSQL** – Structured transactional data
* **MongoDB** – Complaint content and attachment metadata
* **Redis** – Caching, session handling, and rate limiting

---

### Frontend

#### Mobile Application

* **Flutter** – Single codebase for Android and iOS

#### Web Admin Panel

* **React.js**
* **TypeScript**

---

### Cloud & Infrastructure

* Government cloud or AWS / Azure
* Docker containers
* Kubernetes for orchestration
* API Gateway
* S3‑compatible object storage for media files

---

## 12. Security & Privacy

* Support for anonymous complaint submission
* Strict access control for complaint media
* Data retention and deletion policies
* Compliance with Sri Lanka’s Personal Data Protection Act (PDPA)

---

## 13. Future Enhancements

* AI‑based complaint categorization and prioritization
* Duplicate complaint detection
* Public transparency and analytics dashboard
* Whistleblower protection workflows
* Integration with police, courts, and legal systems

---

## 14. Risks & Mitigation

| Risk                               | Mitigation Strategy                              |
| ---------------------------------- | ------------------------------------------------ |
| False or malicious complaints      | Moderation workflows and verification mechanisms |
| Political or administrative misuse | Independent oversight and audit logs             |
| System abuse or overload           | Rate limiting, monitoring, and alerting          |

---

## 15. End-to-End Workflow (Base-Level to Resolution)

This section describes the complete workflow of the system from the **lowest (citizen) level** to **final resolution by higher authorities**.

---

### 15.1 Citizen-Level Workflow (Base Level)

1. **User Opens Mobile App / Web Portal**

   * Select preferred language (Sinhala / Tamil / English)

2. **Complaint Initiation**

   * User selects complaint category:

     * Government-side problem
     * Civilian / public problem
     * Private company problem

3. **Complaint Details Entry**

   * User enters complaint description (text)
   * Uploads supporting evidence:

     * Images (camera or gallery)
     * Videos
     * Audio recordings
   * Optional: Select department or location

4. **Submission Mode Selection**

   * Anonymous submission OR
   * Logged-in submission (if registered)

5. **Complaint Submission**

   * System generates a unique Complaint ID
   * Initial status set to **Submitted**

6. **Citizen Notification**

   * User receives confirmation
   * Complaint becomes visible in user’s tracking dashboard

---

### 15.2 System-Level Workflow (Initial Processing)

7. **Complaint Validation**

   * System validates text and media files
   * Media stored securely via Media Service

8. **Auto-Categorization & Routing**

   * Complaint routed to relevant department based on:

     * Selected category
     * Keywords
     * Location (if provided)

9. **Status Update**

   * Complaint status updated to **Under Review**

---

### 15.3 Admin-Level Workflow (Department Officers)

10. **Admin Dashboard Review**

    * Department admin views incoming complaints
    * Filters by category, urgency, and date

11. **Priority Assignment**

    * Admin assigns priority:

      * Low
      * Medium
      * High
      * Critical

12. **Duplicate / Pattern Detection**

    * System highlights similar or repeated complaints
    * Priority auto-increased if multiple users report same issue

13. **Officer Assignment**

    * Complaint assigned to a responsible officer or unit
    * Status updated to **Assigned**

---

### 15.4 Action & Investigation Workflow

14. **Investigation / Action Taken**

    * Assigned officer reviews complaint and evidence
    * Field investigation or internal inquiry conducted
    * Internal notes added (admin-only)

15. **Interim Updates**

    * Status updated to **Action Taken**
    * Citizen receives progress notifications

---

### 15.5 Communication Workflow

16. **Admin-to-Citizen Communication**

    * Admin may request additional information
    * Citizen can respond via app

17. **Official Response**

    * Admin sends formal response once action is completed

---

### 15.6 Escalation Workflow (Higher Authorities)

18. **Auto / Manual Escalation**

    * Triggered when:

      * SLA time exceeded
      * Priority marked Critical
      * Multiple unresolved complaints

19. **Higher Authority Review**

    * Complaint visible to ministry-level or central admins
    * Additional directives issued

---

### 15.7 Resolution & Closure Workflow

20. **Complaint Resolution**

    * Final action completed
    * Status updated to **Resolved** or **Closed**

21. **Citizen Notification**

    * User notified of resolution
    * Summary of action shared (non-sensitive)

22. **Audit & Logging**

    * All actions stored in immutable audit logs
    * Used for reporting and compliance

---

### 15.8 Post-Resolution (Optional Future Scope)

23. **Citizen Feedback**

    * User rates resolution experience

24. **Analytics & Reporting**

    * Data used for performance dashboards
    * Identifies systemic issues

---

## 16. Conclusion

GovConnect SL ensures a **clear, traceable workflow from the citizen (base level) to the highest government authorities**, with transparency, accountability, and continuous status updates at every stage.
