try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class Appointment(Document):
    def validate(self):
        """Domain validation hook before saving Appointment."""
        pass
