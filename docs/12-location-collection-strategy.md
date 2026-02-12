# Core rule: collect *location*, not *identity*

You never need **who** they are.
You only need **where the problem is happening**.

---

## 1. What “location” you should collect (safe version)

### ✅ Mandatory (safe)

Ask users to select:

* **Province**
* **District**
* **Divisional Secretariat**
* **Grama Niladhari (GN) Division** *(optional but powerful)*

This is **administrative location**, not personal location.

> Example:
> **“Where did the issue occur?”**
> **❌ Not “Where are you now?”**

This avoids tracking the person.

---

### ❌ Avoid by default

* Live GPS tracking
* Exact coordinates auto-captured
* Continuous location access

Those raise trust & legal red flags.

---

## 2. Optional: precise location (only when needed)

Some cases need precision (illegal dumping, road damage).

Handle it like this:

* User **opts in**
* Drop a **pin on a map**
* Store it with **reduced precision**
  (e.g., rounded to ~100–200m)

This protects them while helping authorities.

---

## 3. How location helps you (without exposure)

### A. Smart department routing

You map:

* Issue category + location → department

Example:

* Road issue + Local Authority → Municipal Council
* Bribery + Any → CIABOC
* Land issue + GN → Divisional Secretariat

Routing becomes automatic.

---

### B. Hotspot & trend analysis

You’ll be able to see:

* Which districts have more complaints
* What type of issues spike where
* Departments with slow response times

All **aggregated**, no personal data.

This is HUGE for policy impact.

---

## 4. Protecting location privacy (very important)

### Store location in tiers

* **Tier 1 (public stats):** Province / District only
* **Tier 2 (official view):** DS / GN division
* **Tier 3 (investigation only):** Approximate map pin (if given)

No one sees more than they need.

---

### Hash sensitive signals

If you capture:

* IP address
* Device info

→ Hash them
→ Never display them
→ Use only for abuse detection

---

## 5. Location ≠ reporter location

Always frame it as:

> “Where did the issue occur?”

Not:

> “Where are you reporting from?”

This protects:

* Whistleblowers inside offices
* Contractors
* Citizens reporting powerful actors

---

## 6. Legal & trust messaging (don’t skip this)

Be very explicit:

> “We collect location of the incident to route your complaint and identify problem areas.
> We do NOT track your live location or identity.”

This line alone increases adoption massively.

---

## 7. Simple data model (conceptual)

Just to make this concrete:

* Complaint

  * category
  * province
  * district
  * ds_division
  * gn_division (optional)
  * geo_point (optional, rounded)
  * status
  * assigned_department

User table never stores location.

---

## 8. Sri Lanka–specific advantage

Because Sri Lanka has **clear administrative boundaries**, your approach is actually *better* than GPS-heavy systems used elsewhere.

It feels:

* Familiar
* Official
* Safer

That’s a big win.

---

## Bottom line

You **should** collect location.
Just make sure:
✔ It’s incident-based, not person-based
✔ Mostly administrative, not GPS
✔ Optional precision
✔ Strong messaging

---
