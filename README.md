# LifeDrop — Blood Donation Management System

A local, no-API-key Flask + MySQL mini-project.

## Features
- Account registration, login and logout with password hashing
- Donor profile registration with consent-to-contact
- Search verified and available donors by blood group and city
- Submit and browse blood requests
- Admin dashboard to verify donors and close requests
- Responsive HTML/CSS interface

## Requirements
- Python 3.10+
- MySQL Server 8+
- VS Code (optional)

## Setup (Windows PowerShell)
1. Install and start MySQL Server.
2. Open MySQL Workbench or terminal and run `database/schema.sql`.
3. Create a virtual environment:
   `py -m venv .venv`
4. Activate it:
   `.venv\\Scripts\\Activate.ps1`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and update `DATABASE_URL` with your MySQL password.
7. Run the app:
   `py run.py`
8. Open `http://127.0.0.1:5000`.

## Create an admin account
Register normally, then run this SQL in MySQL Workbench (replace the email):
`UPDATE user SET role='admin' WHERE email='admin@example.com';`

## Important notes
- No third-party API keys are used.
- Donor phone numbers are shown only when the donor opted in to contact sharing and an admin verified the profile.
- Donor availability is self-reported, not a guarantee of medical eligibility or availability. Confirm with the donor and healthcare professionals.
- This starter project is not a medical emergency service. For emergencies, contact a hospital or local emergency service.
- For production use, add CSRF-protected forms, database migrations, rate limiting, audit logs, secure deployment settings, and stronger admin provisioning.

## Project layout
`app/` contains Flask blueprints, models, templates and static assets; `database/` contains SQL setup; `tests/` is reserved for automated tests.


## Expanded Python service layer
The `app/services/` package separates eligibility checks, donor matching,
privacy rules, request lifecycle, inventory calculations, appointments,
reporting, validation, audit helpers, and dashboard metrics from route code.
These modules are ordinary application source, not test fixtures.


## Workflow package
The `app/services/workflows/` package contains validation, normalization, summaries, update operations, field comparisons and role checks for donor, request, camp, inventory, hospital, appointment, account, notification, reporting and audit workflows.


## Operational policy catalogues

The `app/rule_catalogs` package contains domain-separated, immutable policy rule catalogues for donor eligibility, inventory, request priority, cold-chain handling, compliance, security, logistics, reporting, and related workflows. The shared engine exposes `available_catalogues`, `load_catalogue`, `evaluate_rule`, `evaluate_catalogue`, and `catalogue_summary` for runtime use.
