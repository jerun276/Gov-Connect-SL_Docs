# 8. Functional Requirements

## 8.1 Citizen Application Features

### Authentication (Citizen)

- Users can submit complaints anonymously.
- If a user chooses to register and log in, the citizen account must collect only:
  - Username
  - Email
  - Password
- No additional personal details are required for citizen registration beyond username and email.

### Complaint Creation

- Select complaint category
- Complaint categories must be government-side categories (company-related issues allowed only when government-linked and routed to a relevant department)
- Select district first
- Select relevant department or organization || Gov Officials
- Department selection must be filtered by the selected district (example: if user selects **Jaffna District**, show only departments/offices available in **Jaffna**)
- User can optionally target the complaint as:
  - Department complaint (always routed to the relevant department Head Office), or
  - Complaint against an official (GS/DS/DSD/PC/Central)
- Text‑based complaint submission (multilingual)
- Media uploads:

  - Images
  - Videos
  - Audio recordings
  - Documents

### Category-Driven Fields

- Based on the selected complaint category, the complaint form must show relevant fields.
- Example: for **Corruption & Bribery**, the form should require selecting the relevant department and/or officer target.

### Complaints Against Officials (Target Selection)

- If the user selects an official level (GS/DS/DSD/PC/Central), the app must fetch/select the target from the incident location hierarchy.
- The app must prevent selecting targets outside the incident location hierarchy unless the target level is higher than the incident location.

### Direct-to-Target Option (Policy-Controlled)

- If the complaint is against an official, the default routing must follow the safety policy (route to the next higher authority).
- The user can optionally choose a checkbox to send directly to the selected official.
- For complaints against **GS**, the checkbox to send directly to GS must be optional and must be off by default.

- Gallery access
- Camera and microphone access

### Routing & Safety

- If a complaint is about a specific officer or office (example: complaint about a **GS (Grama Sevaka/Secretary)**), the complaint must **bypass that officer/office** and be routed to the **next supervisory level** (example: **DS (Divisional Secretary)**) to reduce the risk of suppression or retaliation.
- When the complaint is routed to a higher authority for safety reasons, the citizen app must show a notice that **resolution may take additional time**.
- For safety-sensitive routing, the citizen-facing UI should avoid disclosing internal assignment details that could expose who is being investigated.
- For complaints about **GS**, evidence impacts prioritization:
  - Text-only complaints may be processed with lower priority and can take longer
  - Complaints with valid evidence (image/video/audio/documents) must be prioritized at the next authority level (example: **DS**)

### AI-Generated Image Detection (Images Only)

- The system must run an AI-generated image detection check for uploaded image files.
- This check applies only to images (not to audio or documents).
- If an image is detected as AI-generated:
  - Reject the complaint submission
  - Add a strike to the user account
- If a user reaches 3 strikes:
  - Ban the account
  - Reject new complaints from that account

### Submission Options

- Registered user submission (username/email + password login)

### Tracking & Updates

- Unique complaint ID generation
- Status tracking stages:

  - Submitted
  - Under Review
  - Assigned
  - Action Taken
  - Resolved / Closed

### Post-Submission Scoring (API-Based)

- After submission, the system may score complaints using the OpenAI API to generate:
  - Risk/credibility signals
  - Priority suggestions
  - Routing suggestions (must still comply with policy rules)
- The scoring process must be asynchronous and must not block complaint submission.
- The system must support a cost-free fallback mode when the API is unavailable:
  - Rule-based scoring, or
  - Mocked scoring responses
- Admins must be able to override priority/risk outputs and every override must be logged in the audit trail.

### Notifications

- In‑app notifications
- Push notifications
- Email/SMS (optional)

### Map & Area Insights (Role-Based)

- The system must provide a Sri Lanka map view and analytics dashboards scoped to the user’s administrative jurisdiction.
- Users must be able to identify which areas have more complaints (“hotspots”) and filter by category, status, priority, and date range.

## 8.2 Admin Panel (Government Officials)

### Authentication & Onboarding (Authorities)

- Authority accounts must include proper official details (at minimum):
  - Full name
  - Official role (GS, DS, District, Provincial, Central)
  - Assigned jurisdiction (GN/GS area, DS division, District, Province)
  - Official email
- Authority account activation must require approval by a higher official.
- If a **GS** requests registration, the request must be approved by the next authority level (example: **DS**) before the GS account becomes active.

### Authority Approval Queue

- Higher officials must be able to view pending authority registration requests.
- Higher officials must be able to approve or reject requests.
- Every approval/rejection must be written to the audit trail.

### Complaint Dashboard

- View all complaints assigned to the admin’s department
- Filter and search by:

  - Category
  - Department
  - Location
  - Date range
  - Priority level

### Map Dashboard (By Role/Jurisdiction)

- GN/GS-level: view hotspot areas and complaint trends within their assigned GN/GS area.
- DS-level: view hotspot areas and compare complaint trends across GN/GS areas under the DS division.
- District-level: view rollups across DS divisions within the district.
- Provincial-level: view rollups across districts within the province.
- Central-level: nationwide rollup across Sri Lanka with drill-down.

### Priority & Escalation Management

- Assign priority levels:

  - Low
  - Medium
  - High
  - Critical

- Identify repeated or duplicate complaints
- Automatically escalate priority based on complaint volume or severity

### Complaint Handling

- Assign complaints to responsible officers
- Add internal notes (visible only to admins)
- Request additional information from the complainant
- Send official responses to citizens

### Status Management

- Every action taken must update the complaint status
- Full action history and audit trail must be maintained
