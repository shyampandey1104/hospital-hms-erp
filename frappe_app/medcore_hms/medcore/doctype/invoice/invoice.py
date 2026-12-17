try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class Invoice(Document):
    def validate(self):
        """Domain validation hook before saving Invoice."""
        pass
