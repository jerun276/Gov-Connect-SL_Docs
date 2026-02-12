# Cost-Free Prototype Plan (BSc + Government Proposal)

This prototype is designed to be **cost-free** to build and demo for a BSc IT project module, while still being credible as a future government deployable solution.

## Objectives

- Deliver a working prototype with the core flows (citizen complaint -> routing -> admin actions -> tracking)
- Keep infrastructure and tooling at **zero cost** for development and demo
- Use **open-source** components that can later be migrated to a government cloud/on-prem deployment

## Core Constraint

- Prototype must avoid paid services and paid APIs.

## Recommended Prototype Scope (Cost-Free)

- Citizen complaint submission
- District-first location selection and department filtering
- Safety-sensitive routing (example: complaints about GS route to DS)
- Evidence upload (store locally for demo)
- Basic admin panel for viewing, assigning, status updates
- Audit trail (minimal but functional)
- Basic map analytics as aggregated counts (optional for prototype)

## Hosting / Deployment Options (Free)

### Option A: Local Demo (Recommended for cost-free)

- Run everything on your laptop/PC:
  - Backend APIs
  - Database
  - Object storage (local folder or MinIO)
  - Admin web app
  - Mobile app (emulator or physical phone)

This is the most reliable way to keep the prototype cost-free.

### Option B: Free Tiers (Only if needed)

Use only if your module requires an online URL. Free tiers change often, so treat them as optional.

- Frontend hosting: GitHub Pages / Cloudflare Pages (free)
- Container hosting: limited free options exist but can be unstable for always-on demos

## Storage (Evidence / Attachments)

For the prototype:

- Store evidence in:
  - Local filesystem, or
  - **MinIO** (S3-compatible, open-source) running locally via Docker

For production concept:

- Keep the design compatible with any S3-compatible storage (government cloud / on-prem object storage)

## Databases (Free / Open Source)

- PostgreSQL (structured data)
- Optional: MongoDB (only if you really need it for early prototype)
- Redis is optional for prototype; you can add later

To keep the prototype simpler, you can start with:

- PostgreSQL only (plus a local object store for files)

## AI / ML (Cost-Free, No External APIs)

For the prototype, the preferred approach is to integrate the OpenAI API for scoring, but keep the demo cost-free by supporting an offline fallback.

- OpenAI API scoring runs **post-submission (async)** to avoid blocking user submit
- Admin override is always available with audit logging
- Cost-free fallback mode:
  - Rule-based scoring (evidence present, GS->DS bypass, duplicate text checks)
  - Or mocked scoring responses for demo/testing

For the prototype demo:

- Use rule-based or mocked scoring if you want to avoid any API usage costs.

## Maps & Location (Cost-Free)

- Collect administrative location (Province/District/DS/GN) as per the location strategy.
- For map visualization in the prototype:
  - Start with simple aggregates per district/division (tables + charts)
  - Optional later: add a free map component using open-source map tiles

## Security & Privacy (Prototype-safe)

- Allow anonymous submissions
- Store incident location, not reporter location
- Do not collect live GPS by default
- Keep audit logs for admin actions

## What to highlight in the Government Proposal

- Prototype proves the flow and governance model at zero cost.
- Production rollout can move to:
  - Government cloud or on-prem Kubernetes
  - Centralized auth, stronger auditing, and scalable object storage
- Same core architecture and data model can scale nationally.
