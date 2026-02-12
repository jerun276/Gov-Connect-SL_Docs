# IT2150 – Assignment 01 (Project Proposal & Initial Planning)

## Presentation Slides + Workload Split (GovConnect SL)

**Module:** IT2150: IT Project (2nd Year, Semester 2, 2026)

**Assignment Mode:** Presentation

**Max duration:** **20 minutes**

**Important rule:** **Each team member must present his/her assigned component.**

**Evidence required:** Meeting Minutes / action logs available during presentation.

---

## 1. How this deck maps to the marking criteria

### 1.1 Evaluation Criteria (what we explicitly cover)

- **Project Scope & Objectives (Group)**
  - Slides 3–6
- **Functional & Non-Functional Requirements (Group)**
  - Slides 7–11
- **Feasibility of Individual Components (Individual)**
  - Slides 12–17 (each member owns one component feasibility)
- **Risks & Mitigation (Group)**
  - Slides 18–19
- **Evidence of Individual Contribution (Individual)**
  - Slide 20 + workload split + meeting minutes + Git evidence
- **Communication / Engagement / Teamwork & Time**
  - Slide 1–2 timing plan + balanced speaker time (≈3 minutes each)
- **Meeting Minutes & Planning Documentation (Group)**
  - Slide 21 + included meeting minutes template in Section 5

---

## 2. Slide deck (copy into PowerPoint / Google Slides)

> Use **one slide per heading below**. You can add screenshots/diagrams as noted.

### Slide 1 — Title

- **GovConnect SL**
- *Government-side Complaint Management Platform*
- Module: IT2150 — Assignment 01
- Group: [Add group number]
- Members: [Add names + student IDs]

**Speaker notes:**

- Quick intro to what we’re proposing and what we’ll cover in 20 minutes.

---

### Slide 2 — Agenda + Timing (20 minutes)

- Problem & motivation (2 mins)
- Scope & objectives (4 mins)
- Users + high-level requirements (5 mins)
- Feasibility (6 mins; 1 min each member)
- Risks & mitigation (2 mins)
- Work split + evidence + Q&A (1 min + Q&A)

**Speaker notes:**

- Mention that each member presents their assigned component.

---

### Slide 3 — Problem Statement

- Current complaint handling is:
  - slow, inconsistent, and non-transparent
  - hard to route to the correct responsible government unit
  - limited tracking/visibility for citizens
- Citizens need an accessible, trackable complaint channel.

**Speaker notes:**

- State the real-world pain: delays, misrouting, lack of accountability.

---

### Slide 4 — Proposed Solution (GovConnect SL)

- A platform to **submit and track government-related complaints**
- Channels:
  - Mobile app (citizens)
  - Web app (citizens + officers)
  - Admin panel (government officials)
- Features:
  - structured complaint intake (category + location + department)
  - policy-based routing
  - status tracking + notifications

---

### Slide 5 — Scope (What is IN)

- Government-side complaints only
  - Includes company-related complaints **only if government-linked** (e.g., service regulation, public services)
- Complaint lifecycle:
  - submit → validate → route → investigate/handle → update status → resolve
- Role-based access (officials see only their jurisdiction)
- AI-generated image detection (images only) + strike system

---

### Slide 6 — Out of Scope (What is OUT)

- Personal disputes (person-to-person, family issues)
- “Central super admin authority” features (removed for now)
- Full public transparency portal (future)
- Automated final decision-making by AI (AI only assists scoring/routing suggestions)

---

### Slide 7 — Target Users

- **Citizens** (Sinhala/Tamil/English)
  - minimal registration: **username + email + password**
  - anonymous submission may be allowed (policy-dependent)
- **Government officials (Admins)**
  - GS / DS / District / Provincial roles
- **Department heads** (head office routing for department complaints)
- **Developer admin** (platform configuration/ops)

---

### Slide 8 — High-Level Functional Requirements (Citizen)

- Create complaint:
  - category (government-side only)
  - incident location (district first)
  - optional department/organization
  - optionally: official-targeted complaint vs department complaint
- Upload evidence
  - **AI-generated image detection (images only)**
  - strike policy: 3 strikes → ban
- Track complaint status with unique complaint ID
- Notifications (in-app; email/SMS optional)

---

### Slide 9 — High-Level Functional Requirements (Government/Admin)

- Authority onboarding:
  - official details + approval by higher official (e.g., GS approved by DS)
- Complaint dashboard:
  - view assigned complaints; filter by location/category/date/priority
- Handling actions:
  - assign officer, internal notes, request more info, update status
- Map analytics:
  - scoped by role/jurisdiction

---

### Slide 10 — Key Non-Functional Requirements

- Security & privacy:
  - password hashing, audit logs for approvals/overrides
  - role-based access controls
- Performance:
  - async scoring and media checks (submission should not block unnecessarily)
- Reliability:
  - fallback mode if external scoring API unavailable
- Usability:
  - multilingual UX; simple complaint flow

---

### Slide 11 — Proposed Tech Stack

- Prototype architecture: modular monolith (single deployable backend with clear internal modules)
- Backend: Java 17 + Spring Boot
- Security: Spring Security (OAuth2 / JWT) + RBAC + audit logs
- Databases:
  - PostgreSQL (transactional data)
  - MongoDB (complaint content + attachment metadata)
  - Redis (caching / sessions / rate limiting)
- Mobile app: React Native (Android + iOS)
- Web admin panel: React.js + TypeScript
- Media storage (prototype): local filesystem or MinIO (S3-compatible)
- AI integrations (prototype):
  - OpenAI API for post-submission scoring (async) + fallback mode
  - AI-generated image detection (images only) + strike/ban enforcement

---

## 3. Feasibility analysis (Individual components)

> **Requirement from rubric:** feasibility per individual component.
> Each member presents one component feasibility and shows (tech, time, skills, resources) justification.

### Slide 12 — Feasibility Component 1: Backend (APIs + DB)

- Tech feasibility:
  - REST API for complaints, users, roles, routing
  - DB schema for complaints/status history/audit trail
- Time feasibility:
  - MVP endpoints first: auth, submit, list/assign, status updates
- Skills/resources:
  - Java 17, Spring Boot, PostgreSQL (plus MongoDB/Redis if needed)
- Key risks:
  - access control correctness; audit trail integrity

---

### Slide 13 — Feasibility Component 2: Web App (Citizen + Admin Web)

- Tech feasibility:
  - citizen submission + tracking
  - admin dashboards and filters
- Time feasibility:
  - incremental screens; reuse API contracts
- Skills/resources:
  - React.js + TypeScript; component library
- Key risks:
  - role-based UI complexity; usability

---

### Slide 14 — Feasibility Component 3: Mobile App (Citizen)

- Tech feasibility:
  - cross-platform (React Native)
  - camera/gallery integration
- Time feasibility:
  - MVP: submit + upload + track + notifications
- Skills/resources:
  - mobile dev + API integration
- Key risks:
  - media upload reliability; offline/poor network

---

### Slide 15 — Feasibility Component 4: Complaint Routing Engine

- Tech feasibility:
  - rules-based routing (district-first department filter; safety bypass rules)
- Time feasibility:
  - implement policy rules first; later optimization
- Skills/resources:
  - backend rules module + tests
- Key risks:
  - incorrect routing edge cases; policy changes

---

### Slide 16 — Feasibility Component 5: AI Scoring + Fallback

- Tech feasibility:
  - post-submission async scoring using API
  - fallback: rule-based/mock scoring
- Time feasibility:
  - start with simple rubric signals; iterate
- Skills/resources:
  - API integration; prompt/version control
- Key risks:
  - cost/latency; inconsistent outputs; mitigation via override + audit

---

### Slide 17 — Feasibility Component 6: AI-Generated Image Detection + Strike System

- Tech feasibility:
  - image-only detection API/library
  - strike counter per account; reject on detection
- Time feasibility:
  - start with simple detection integration + logging
- Skills/resources:
  - media pipeline; moderation policy
- Key risks:
  - false positives; mitigation: thresholding, review flow, appeal option (future)

---

## 4. Risks & Mitigation

### Slide 18 — Key Project Risks

- Technical:
  - incorrect routing; insecure role access; media pipeline failures
- Operational:
  - onboarding approvals; department adoption
- Schedule:
  - scope creep; underestimated mobile effort
- Security/privacy:
  - data leakage; audit trail gaps

---

### Slide 19 — Mitigation Strategies

- Define and lock MVP scope early
- Test routing rules with sample scenarios
- Enforce RBAC + audit logs from day 1
- Stage deliverables: API first, then web/mobile, then AI integrations
- Keep fallback modes for external services

---

## 5. Individual contribution evidence + Workload split (6 members)

### Slide 20 — Equal Workload Plan (Everyone does Backend + Web + Mobile)

**Goal:** Divide the team into 3 implementation groups (2 members each): **Backend**, **Web**, and **Mobile**, with equal workload within each group.

> Replace M1..M6 with real names.

#### Backend Group (M1 + M2)

- Spring Boot core APIs + security (Spring Security OAuth2/JWT)
- Data model + database integration (PostgreSQL, optional MongoDB/Redis)
- Complaint routing rules + status history + audit logs

#### Web Group (M3 + M4)

- React.js + TypeScript admin panel
- Admin flows: queue, filters, assignment, status updates, overrides (if included)

#### Mobile Group (M5 + M6)

- React Native citizen app
- Complaint submission + media upload + tracking timeline
- Basic notification hooks (MVP)

**Speaker notes:**

- Emphasize equal workload and that each member will present their assigned component.

---

### Slide 21 — Meeting Minutes & Planning Documentation

- Show evidence:

  - meeting agendas, minutes, action items
  - decisions + task ownership
  - weekly progress logs
- Keep in shared folder + optionally in repo under `docs/meeting-minutes/`

---

## 6. Presenter rotation (≈3 minutes each)

- **M1 (3 mins):** Slides 1–3 (title, agenda, problem)
- **M2 (3 mins):** Slides 4–6 (solution, scope, out-of-scope)
- **M3 (3 mins):** Slides 7–8 (users + citizen requirements)
- **M4 (3 mins):** Slides 9–11 (admin + NFR + tech stack)
- **M5 (4 mins):** Slides 12–14 (backend/web/mobile feasibility)
- **M6 (4 mins):** Slides 15–21 (routing + AI feasibility, risks, workload, minutes)

> Adjust so each member presents their own feasibility component slide too (Slides 12–17).

---

## 7. Meeting minutes template (copy/paste)

### Meeting Minutes — Template

- **Date:** YYYY-MM-DD
- **Time:** HH:MM–HH:MM
- **Mode:** Onsite / Online
- **Attendees:**
  - M1:
  - M2:
  - M3:
  - M4:
  - M5:
  - M6:
- **Agenda:**
  1.
  2.
  3.
- **Discussion Summary:**

  - [Add key discussion points]
- **Decisions Made:**

  - [Add decisions]
- **Action Items (Owner + Due Date):**
  - [ ] Task — Owner — Due
  - [ ] Task — Owner — Due
- **Risks/Issues Raised:**

  - [Add risks/issues]
- **Next Meeting:** YYYY-MM-DD HH:MM

---

## 8. Checklist before presenting

- Confirm deck time is **≤ 20 minutes**
- Ensure **each member speaks** and covers their assigned component
- Bring meeting minutes evidence (print or digital)
- Prepare 1–2 backup slides (optional) for Q&A:
  - DB schema overview
  - Architecture diagram
  - Routing rules examples
