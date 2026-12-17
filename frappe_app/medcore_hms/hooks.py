app_name = "medcore_hms"
app_title = "MedCore Hospital & Multi-Specialty Clinic ERP"
app_publisher = "Shyamkumar Pandey"
app_description = "Full-Stack Hospital Management System covering OPD, IPD Beds, Lab Diagnostics, Pharmacy & Billing"
app_email = "shyam@samwadini.in"
app_license = "MIT"

required_apps = ["frappe"]

scheduler_events = {
    "daily": [
        "medcore_hms.api.sync_daily_summary"
    ]
}
