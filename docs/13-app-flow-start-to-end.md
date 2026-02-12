# App Flow (Start to End)

This document describes how GovConnect SL works end-to-end from a citizen submitting a complaint to resolution and analytics, aligned with the location-first privacy strategy.

## Core Principles

- Location is **incident location**, not reporter location
- Default to **administrative location** (Province/District/DS/GN), not GPS
- Support **anonymous** submissions
- Safety-sensitive routing (example: complaints about **GS**) must **bypass** that officer/office
- Citizen registration should collect minimal data (username + email + password only)
- Authority onboarding must be approved by a higher authority before activation (example: GS approved by DS)

## 1. Citizen App Flow

### 1.1 App Start

1. User opens the app
2. User selects language (Sinhala / Tamil / English)

### 1.2 Start a New Complaint

1. User taps "New Complaint"
2. User selects complaint category (government-side)
3. User selects **incident location** (administrative):

   - Province
   - District
   - Divisional Secretariat (DS)
   - Grama Niladhari (GN) Division (optional)

4. Complaint target selection:

   - Department complaint, or
   - Complaint against an official (GS/DS/DSD/PC/Central)

5. If department complaint, department selection (optional) is **district-first**:

   - After selecting District, the app lists only departments/offices available in that District
   - The complaint is routed to the selected department Head Office

6. If complaint against an official, target selection must follow the incident location hierarchy:

   - Ask the user which official level they are complaining about
   - If the user selects GS, fetch GS/GN options from the incident location
   - Default routing is to the next higher authority level (example: GS -> DS)
   - Optional checkbox to send directly to the selected official (off by default for GS)

7. User enters complaint details:

   - Description (multilingual)
   - Evidence uploads (images/videos/audio)

8. Optional precise location (only when needed):

   - User opts in to drop a pin
   - System stores a reduced-precision geo point (rounded)

### 1.3 Submission Mode

1. User chooses:

   - Registered submission (username/email + password)

2. System generates a Complaint ID
3. Citizen sees confirmation and tracking view

## 2. System Processing & Routing

### 2.1 Validation

- Validate text and media
- Store media securely

- For image files, run AI-generated image detection:
  - If AI-generated, reject the complaint and add a strike
  - After 3 strikes, ban the account and reject future complaints

### 2.1.1 Post-Submission Scoring (API-Based)

- After submission, the system can run an async scoring job using the OpenAI API to generate:
  - Risk/credibility signals
  - Priority suggestions
  - Routing suggestions (must still follow policy rules like GS->DS bypass)
- To keep the prototype cost-free, the system must support a fallback mode when the API is unavailable:
  - Rule-based scoring, or
  - Mocked scoring responses
- Admins can override any suggested priority/risk labels, and all overrides must be written to the audit trail.

### 2.2 Routing Rules (Key)

Routing is based on:

- Category
- Administrative location (Province/District/DS/GN)
- Department mapping for the selected District
- Safety-sensitive bypass rules
- Post-submission scoring outputs (when available)

#### Safety-Sensitive Bypass (Example)

- If a complaint is **about GS**, do **not** route to GS
- Route to the **next supervisory authority** (example: **DS**)
- Citizen sees a notice that the resolution may take additional time

#### Evidence-Based Prioritization (Example: Complaints About GS)

- If a complaint about **GS** is submitted as **text only**, it may be processed with lower priority and can take longer.
- If a complaint about **GS** includes **valid evidence** (image/video/audio/documents), it must be placed on the **priority list** for the next authority level (example: **DS**).

### 2.3 Status Updates

- Submitted
- Under Review
- Assigned
- Action Taken
- Resolved / Closed

## 3. Admin Handling Flow (By Level)

### 3.0 Authority Onboarding & Approval

1. Authority submits a registration request with official details and jurisdiction
2. Higher authority reviews and approves/rejects the request
3. GS registration requests must be approved by DS before activation
4. All approval actions are written to the audit trail

### 3.1 Department / Officer Handling

1. Admin views complaint queue for their jurisdiction/department
2. Assign priority (Low/Medium/High/Critical)
3. Assign to responsible officer/unit
4. Add internal notes (admin-only)
5. Request additional info (if needed)
6. Provide an official response
7. Update status with each action

### 3.2 Escalation

Escalation can be automatic or manual:

- SLA exceeded
- Critical priority
- High volume/repeated complaints

Escalated complaints become visible to higher authority levels (DS/District/Provincial/Central depending on the structure).

## 4. Role-Based Map & Analytics Flow

### 4.1 What each role sees

- GN/GS-level: hotspots and trends within their jurisdiction (access governed by role + safety rules)
- DS-level: compare GN/GS sections, trends, and SLA breaches
- District-level: compare DS divisions
- Provincial-level: compare districts
- Central-level: nationwide rollup with drill-down

### 4.2 Privacy Tiers for Location

- Tier 1 (public stats): Province/District
- Tier 2 (official view): DS/GN
- Tier 3 (investigation only): approximate map pin (if provided)

## 5. Resolution & Closure

1. Final action completed by responsible authority
2. Complaint marked Resolved or Closed
3. Citizen receives final update (non-sensitive summary)
4. All actions recorded to the audit trail

## 6. Messaging to Build Trust (Must-have)

- "We collect the location of the incident to route your complaint and identify problem areas. We do NOT track your live location or identity."
