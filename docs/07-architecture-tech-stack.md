# Architecture Decision & Proposed Technology Stack

## Why Microservices Architecture?

- Independent scaling of core services (complaints, media, notifications)
- Better fault isolation and system resilience
- Easier integration with existing and future government systems
- Supports future expansion such as AI‑based analysis and public dashboards

## Prototype Architecture (Cost-Free)

For the university prototype, implement a **modular monolith** first (single deployable backend) and keep clear internal module boundaries so it can evolve into microservices later.

- Keeps development and deployment simple for a cost-free demo
- Avoids the operational overhead of service discovery/config servers/Kubernetes during prototyping
- Still supports splitting into microservices later if needed

## Why Java?

- Mature and stable ecosystem widely trusted in enterprise and government systems
- Strong security frameworks and libraries
- Excellent support for microservices via Spring Boot and Spring Cloud
- Long‑term maintainability and performance

## Proposed Technology Stack

### Backend

- **Java 17**
- **Spring Boot**
- **Spring Security with OAuth2 / JWT**

For the prototype, Spring Cloud components (Config Server, Service Discovery, API Gateway) are optional and can be added later if you split services.

### Backend Modules (Prototype)

1. **Authentication & RBAC Module**

   - User authentication and authorization
   - Role and permission management

2. **Complaint Management & Routing Module**

   - Complaint creation, updates, and status handling
   - District-first department selection
   - Safety-sensitive routing (example: GS complaints bypass GS and route to DS)
   - Evidence-based prioritization rules (example: GS complaints with evidence prioritized at DS)

3. **Media Management Module**

   - Image, video, and audio uploads
   - Media validation, compression, and secure storage
   - AI-generated image detection for image files (prototype policy enforcement)
   - Strike/ban enforcement hooks (reject submission when policy triggers)

4. **Admin Case Handling Module**

   - Complaint assignment
   - Priority and escalation logic
   - Admin override actions with audit trail

5. **Notification Module**

   - Push notifications
   - Email and SMS alerts

6. **Audit & Logging Module**

   - Immutable logs for compliance and transparency

7. **AI Scoring Module (Post-Submission)**

   - Post-submission async scoring (risk, priority suggestion)
   - OpenAI API integration (prototype)
   - For cost-free demos: support a fallback mode (rule-based or mocked scoring) when API is not available

### Databases

- **PostgreSQL** – Structured transactional data
- **MongoDB** – Complaint content and attachment metadata
- **Redis** – Caching, session handling, and rate limiting

### Frontend

#### Mobile Application

- **React Native** – Single codebase for Android and iOS

#### Web Admin Panel

- **React.js**
- **TypeScript**

### Cloud & Infrastructure

- Prototype: local deployment (cost-free)
  - Docker (optional)
  - S3‑compatible object storage: local filesystem or MinIO
- Production concept: government cloud or on-prem
  - Docker + Kubernetes
  - API Gateway
  - S3‑compatible object storage for media files

## Work Split for a 6-Member Team (Suggested)

Assign each member an owner area with clear interfaces.

1. **Mobile App (React Native)**

   - Complaint submission UI
   - District-first incident location selection
   - Media/document upload
   - Complaint tracking

2. **Admin Web Panel (React + TypeScript)**

   - Complaint queue views
   - Filters (category, location, status, priority)
   - Priority changes and admin override UI

3. **Backend Core (Spring Boot + PostgreSQL)**

   - Complaint APIs + data model
   - Routing logic + GS->DS bypass
   - Department directory filtered by district

4. **Media + Notifications**

   - Evidence storage integration (local/MinIO)
   - Media validation rules
   - Notification hooks (in-app; email/SMS optional for prototype)

5. **AI/Analytics**

   - Post-submission scoring service (OpenAI API integration)
   - Duplicate detection (optional)
   - Basic area insights / aggregates

6. **QA/DevOps/Integration**

   - Local deployment scripts and environment setup
   - API contracts, integration testing, demo readiness
   - Audit log verification and documentation
