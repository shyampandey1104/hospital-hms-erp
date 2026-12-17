    export const APP_META = {
  "title": "MedCore Hospital & Multi-Specialty Clinic ERP",
  "subtitle": "Full-Stack Hospital Management System covering OPD, IPD Beds, Lab Diagnostics, Pharmacy & Billing",
  "brand": "MedCore",
  "accent": "teal",
  "accentHex": "#0d9488",
  "stack": "React 18 \u2022 FastAPI \u2022 Frappe Module"
};

    export const KPI_CARDS = [
  {
    "label": "Active IPD Admissions",
    "value": "142 / 180",
    "delta": "+8.4%"
  },
  {
    "label": "Today's OPD Visits",
    "value": "318",
    "delta": "+14.2%"
  },
  {
    "label": "Monthly Revenue",
    "value": "\u20b948.6L",
    "delta": "+11.5%"
  },
  {
    "label": "Pending Lab Reports",
    "value": "19",
    "delta": "-6.1%"
  }
];

    export const REVENUE_SERIES = [
  {
    "month": "Jul",
    "value": 34
  },
  {
    "month": "Aug",
    "value": 38
  },
  {
    "month": "Sep",
    "value": 41
  },
  {
    "month": "Oct",
    "value": 43
  },
  {
    "month": "Nov",
    "value": 46
  },
  {
    "month": "Dec",
    "value": 49
  }
];

    export const MODULES = [
  {
    "key": "patients",
    "label": "Patients & UHID",
    "singular": "Patient",
    "endpoint": "/api/patients",
    "fields": [
      {
        "name": "uhid",
        "label": "UHID",
        "type": "text",
        "primary": true,
        "placeholder": "UHID-2026-001"
      },
      {
        "name": "full_name",
        "label": "Patient Name",
        "type": "text",
        "primary": true
      },
      {
        "name": "department",
        "label": "Department",
        "type": "select",
        "options": [
          "Cardiology",
          "Orthopedics",
          "Pediatrics",
          "General Medicine",
          "Neurology"
        ],
        "default": "Cardiology"
      },
      {
        "name": "doctor",
        "label": "Attending Doctor",
        "type": "text"
      },
      {
        "name": "phone",
        "label": "Phone",
        "type": "text"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Admitted",
          "Active",
          "Completed",
          "Critical"
        ],
        "default": "Admitted"
      }
    ],
    "seed": [
      {
        "id": 1,
        "uhid": "UHID-2026-101",
        "full_name": "Rajeshwar Sharma",
        "department": "Cardiology",
        "doctor": "Dr. Ananya Mehta",
        "phone": "+91 98201 11234",
        "status": "Admitted"
      },
      {
        "id": 2,
        "uhid": "UHID-2026-102",
        "full_name": "Priya Deshmukh",
        "department": "Orthopedics",
        "doctor": "Dr. Vikram Joshi",
        "phone": "+91 98112 55410",
        "status": "Active"
      },
      {
        "id": 3,
        "uhid": "UHID-2026-103",
        "full_name": "Aarav Kulkarni",
        "department": "Pediatrics",
        "doctor": "Dr. Neha Kapoor",
        "phone": "+91 99204 88122",
        "status": "Completed"
      },
      {
        "id": 4,
        "uhid": "UHID-2026-104",
        "full_name": "Suresh Nair",
        "department": "Neurology",
        "doctor": "Dr. R. Subramanian",
        "phone": "+91 97654 22109",
        "status": "Critical"
      }
    ]
  },
  {
    "key": "appointments",
    "label": "OPD Appointments",
    "singular": "Appointment",
    "endpoint": "/api/appointments",
    "fields": [
      {
        "name": "token_no",
        "label": "Token",
        "type": "text",
        "primary": true
      },
      {
        "name": "patient_name",
        "label": "Patient",
        "type": "text",
        "primary": true
      },
      {
        "name": "doctor_name",
        "label": "Doctor",
        "type": "text"
      },
      {
        "name": "visit_date",
        "label": "Date",
        "type": "date"
      },
      {
        "name": "fee",
        "label": "OPD Fee (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Scheduled",
          "In Progress",
          "Completed",
          "Cancelled"
        ],
        "default": "Scheduled"
      }
    ],
    "seed": [
      {
        "id": 1,
        "token_no": "OPD-014",
        "patient_name": "Meera Iyer",
        "doctor_name": "Dr. Ananya Mehta",
        "visit_date": "2026-12-17",
        "fee": 800,
        "status": "In Progress"
      },
      {
        "id": 2,
        "token_no": "OPD-015",
        "patient_name": "Karan Malhotra",
        "doctor_name": "Dr. Vikram Joshi",
        "visit_date": "2026-12-17",
        "fee": 600,
        "status": "Scheduled"
      },
      {
        "id": 3,
        "token_no": "OPD-016",
        "patient_name": "Sunita Verma",
        "doctor_name": "Dr. Neha Kapoor",
        "visit_date": "2026-12-17",
        "fee": 500,
        "status": "Completed"
      }
    ]
  },
  {
    "key": "beds",
    "label": "IPD Wards & Beds",
    "singular": "Bed Allocation",
    "endpoint": "/api/beds",
    "fields": [
      {
        "name": "bed_code",
        "label": "Bed Code",
        "type": "text",
        "primary": true
      },
      {
        "name": "ward",
        "label": "Ward",
        "type": "select",
        "options": [
          "ICU",
          "Private Deluxe",
          "Semi-Private",
          "General Ward",
          "NICU"
        ],
        "default": "ICU"
      },
      {
        "name": "patient_name",
        "label": "Occupant",
        "type": "text"
      },
      {
        "name": "daily_rate",
        "label": "Rate/Day (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Occupied",
          "Active",
          "Pending"
        ],
        "default": "Occupied"
      }
    ],
    "seed": [
      {
        "id": 1,
        "bed_code": "ICU-04",
        "ward": "ICU",
        "patient_name": "Suresh Nair",
        "daily_rate": 12500,
        "status": "Occupied"
      },
      {
        "id": 2,
        "bed_code": "DLX-208",
        "ward": "Private Deluxe",
        "patient_name": "Rajeshwar Sharma",
        "daily_rate": 6500,
        "status": "Occupied"
      },
      {
        "id": 3,
        "bed_code": "SEM-112",
        "ward": "Semi-Private",
        "patient_name": "Available",
        "daily_rate": 3500,
        "status": "Active"
      }
    ]
  },
  {
    "key": "billing",
    "label": "Billing & TPA Claims",
    "singular": "Invoice",
    "endpoint": "/api/billing",
    "fields": [
      {
        "name": "invoice_no",
        "label": "Invoice #",
        "type": "text",
        "primary": true
      },
      {
        "name": "patient_name",
        "label": "Patient",
        "type": "text",
        "primary": true
      },
      {
        "name": "payer",
        "label": "Payer / TPA",
        "type": "text"
      },
      {
        "name": "amount",
        "label": "Amount (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Paid",
          "Pending",
          "Approved",
          "Overdue"
        ],
        "default": "Pending"
      }
    ],
    "seed": [
      {
        "id": 1,
        "invoice_no": "INV-HMS-901",
        "patient_name": "Rajeshwar Sharma",
        "payer": "Star Health TPA",
        "amount": 145000,
        "status": "Approved"
      },
      {
        "id": 2,
        "invoice_no": "INV-HMS-902",
        "patient_name": "Priya Deshmukh",
        "payer": "Self Pay",
        "amount": 28400,
        "status": "Paid"
      },
      {
        "id": 3,
        "invoice_no": "INV-HMS-903",
        "patient_name": "Suresh Nair",
        "payer": "HDFC Ergo TPA",
        "amount": 210000,
        "status": "Pending"
      }
    ]
  }
];
