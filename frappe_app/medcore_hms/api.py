"""Whitelisted Frappe API endpoints for MedCore Hospital & Multi-Specialty Clinic ERP."""
try:
    import frappe
except ImportError:
    frappe = None


def _whitelist(fn):
    return frappe.whitelist()(fn) if frappe else fn


@_whitelist
def get_erp_dashboard():
    """Return high-level KPI metrics for React frontend integration."""
    if not frappe:
        return {"status": "standalone", "app": "medcore_hms"}
    return {
        "app": "medcore_hms",
        "doctypes": ['Patient', 'Appointment', 'Bed Allocation', 'Invoice'],
    }


def sync_daily_summary():
    """Scheduled daily job for automated notifications and ledger sync."""
    if frappe:
        frappe.logger().info("Running daily summary sync for medcore_hms")
