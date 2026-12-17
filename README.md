    # MedCore Hospital & Multi-Specialty Clinic ERP

    > Full-Stack Hospital Management System covering OPD, IPD Beds, Lab Diagnostics, Pharmacy & Billing

    ![Stack](https://img.shields.io/badge/Stack-React%20%2B%20FastAPI%20%2B%20Frappe-0f172a?style=flat-square)
    ![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Tailwind%20CSS-2563eb?style=flat-square)
    ![License](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)

    ## Architecture Overview

    ```mermaid
    flowchart LR
        UI["React 18 + Vite + Tailwind Dashboard"] -->|REST JSON| API["FastAPI + SQLAlchemy Backend"]
        API --> DB["Persistent Database / Seed Engine"]
        API -.->|Optional Sync| FRAPPE[Frappe / ERPNext App DocTypes]
    ```

    ## Core Modules Included

    - **Patients & UHID** (`/api/patients`): Manage Patient records with real-time search, creation modal, status workflows, and deletion.
- **OPD Appointments** (`/api/appointments`): Manage Appointment records with real-time search, creation modal, status workflows, and deletion.
- **IPD Wards & Beds** (`/api/beds`): Manage Bed Allocation records with real-time search, creation modal, status workflows, and deletion.
- **Billing & TPA Claims** (`/api/billing`): Manage Invoice records with real-time search, creation modal, status workflows, and deletion.

    ## REST API Reference

    | Methods | Endpoint | Description |
    | --- | --- | --- |
    | `GET` | `/health` | Service health check |
    | `GET` | `/api/dashboard` | Real-time KPI & record count summary |
    | `GET / POST / DELETE` | `/api/patients` | Full CRUD for Patients & UHID |
| `GET / POST / DELETE` | `/api/appointments` | Full CRUD for OPD Appointments |
| `GET / POST / DELETE` | `/api/beds` | Full CRUD for IPD Wards & Beds |
| `GET / POST / DELETE` | `/api/billing` | Full CRUD for Billing & TPA Claims |

    ## Quick Start

    ### 1. Run Backend API
    ```bash
    cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8001
    ```

    ### 2. Run React Frontend
    ```bash
    cd frontend
    npm install
    npm run dev
    ```

    ### 3. Run with Docker Compose
    ```bash
    docker compose up --build
    ```

    ### Frappe / ERPNext Bench Installation
    ```bash
    bench get-app https://github.com/shyampandey1104/hospital-hms-erp
    bench --site your-site.local install-app medcore_hms
    ```

    ## Project Structure

    ```text
    hospital-hms-erp/
    ├── backend/          # FastAPI + SQLAlchemy REST API, models, seed data & tests
    ├── frontend/         # React 18 + Vite + Tailwind CSS + Recharts Dashboard
    ├── frappe_app/       # Frappe / ERPNext custom DocTypes & whitelisted APIs
    ├── docker-compose.yml
    └── README.md
    ```

    ## Author

    Built by **Shyamkumar Pandey** ([@shyampandey1104](https://github.com/shyampandey1104)).
