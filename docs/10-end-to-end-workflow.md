# 15. End-to-End Workflow (Base-Level to Resolution)

This section describes the complete workflow of the system from the **lowest (citizen) level** to **final resolution by higher authorities**.

## 15.1 Citizen-Level Workflow (Base Level)

1. **User Opens Mobile App / Web Portal**

   - Select preferred language (Sinhala / Tamil / English)

1. **Complaint Initiation**

   - User selects complaint category (government-side):
     - Corruption & Bribery
     - Public Services & Infrastructure
     - Law & Safety
     - Healthcare & Education
     - Administrative & Bureaucracy Issues
     - Social Welfare & Benefits
     - Environment & Public Spaces
     - Others / Miscellaneous

1. **Complaint Details Entry**

   - User selects district first
   - User enters complaint description (text)
   - Uploads supporting evidence:

     - Images (camera or gallery)
     - Videos
     - Audio recordings

   - Select complaint target:
     - Department (always routed to the relevant department Head Office), or
     - Official (GS/DS/DSD/PC/Central)

   - If targeting an official, the app fetches/limits selection to the incident location hierarchy
   - If the complaint is about a specific officer/office (example: **GS**), the default route is to the next supervisory level (example: **DS**) for safety
   - Optional checkbox: send directly to the selected official (off by default for GS)

   - Select department (list is filtered by selected district)

1. **Submission Mode Selection**

   - Anonymous submission OR
   - Logged-in submission (username/email + password)

1. **Complaint Submission**

   - System generates a unique Complaint ID
   - Initial status set to **Submitted**

1. **Citizen Notification**

   - User receives confirmation
   - If routed to a higher authority for safety reasons, user sees a notice that resolution may take additional time
   - For complaints about **GS**, user is informed that adding valid evidence (image/video/audio/documents) will help prioritize the case at the next authority level
   - Complaint becomes visible in user’s tracking dashboard

## 15.2 System-Level Workflow (Initial Processing)

1. **Complaint Validation**

   - System validates text and media files
   - Media stored securely via Media Service

   - For image files, run AI-generated image detection:
     - If AI-generated, reject the complaint and add a strike
     - After 3 strikes, ban the account and reject future complaints

1. **Post-Submission Scoring (API-Based, Optional)**

   - After submission, the system can call the OpenAI API asynchronously to generate risk/credibility signals and priority suggestions
   - If the API is not available, use a cost-free fallback mode (rule-based or mocked scoring)
   - Admins can override scoring outputs, with full audit logging

1. **Auto-Categorization & Routing**

   - Complaint routed to relevant department based on:

     - Selected category
     - Keywords
     - Location (if provided)
     - Safety-sensitive bypass rules (example: complaints about **GS** are routed to **DS**, not GS)

1. **Status Update**

   - Complaint status updated to **Under Review**

## 15.3 Admin-Level Workflow (Department Officers)

### Authority Registration & Approval (Onboarding)

1. **Authority Registration Request**

   - A government official submits a registration request with official details and jurisdiction

1. **Higher-Official Approval**

   - A higher official reviews the request and approves or rejects it
   - Example: **GS** registration requests must be approved by **DS** before the account becomes active
   - All approval actions are written to the audit trail

1. **Admin Dashboard Review**

    - Department admin views incoming complaints
    - Filters by category, urgency, and date

1. **Priority Assignment**

    - Admin assigns priority:

      - Low
      - Medium
      - High
      - Critical

1. **Duplicate / Pattern Detection**

    - System highlights similar or repeated complaints
    - Priority auto-increased if multiple users report same issue

1. **Officer Assignment**

    - Complaint assigned to a responsible officer or unit
    - Status updated to **Assigned**

## 15.4 Action & Investigation Workflow

1. **Investigation / Action Taken**

    - Assigned officer reviews complaint and evidence
    - Field investigation or internal inquiry conducted
    - Internal notes added (admin-only)

1. **Interim Updates**

    - Status updated to **Action Taken**
    - Citizen receives progress notifications

## 15.5 Communication Workflow

1. **Admin-to-Citizen Communication**

    - Admin may request additional information
    - Citizen can respond via app

1. **Official Response**

    - Admin sends formal response once action is completed

## 15.6 Escalation Workflow (Higher Authorities)

1. **Auto / Manual Escalation**

    - Triggered when:

      - SLA time exceeded
      - Priority marked Critical
      - Multiple unresolved complaints

1. **Higher Authority Review**

    - Complaint visible to ministry-level or central admins
    - Additional directives issued

## 15.7 Resolution & Closure Workflow

1. **Complaint Resolution**

    - Final action completed
    - Status updated to **Resolved** or **Closed**

1. **Citizen Notification**

    - User notified of resolution
    - Summary of action shared (non-sensitive)

1. **Audit & Logging**

    - All actions stored in immutable audit logs
    - Used for reporting and compliance

## 15.8 Post-Resolution (Optional Future Scope)

1. **Citizen Feedback**

    - User rates resolution experience

1. **Analytics & Reporting**

    - Data used for performance dashboards
    - Identifies systemic issues
