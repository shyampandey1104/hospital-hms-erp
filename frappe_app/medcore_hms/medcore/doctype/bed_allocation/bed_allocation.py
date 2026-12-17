try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class BedAllocation(Document):
    def validate(self):
        """Domain validation hook before saving Bed Allocation."""
        pass
