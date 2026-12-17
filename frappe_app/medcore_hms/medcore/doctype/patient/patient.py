try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class Patient(Document):
    def validate(self):
        """Domain validation hook before saving Patient."""
        pass
