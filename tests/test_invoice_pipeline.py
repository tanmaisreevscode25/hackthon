import tempfile
import unittest
from pathlib import Path

import fitz

from invoiceIQ.extraction import (
    extract_invoice_fields,
    extract_invoice_text,
    invoice_total_mismatch,
)
from invoiceIQ.storage import load_invoice_history, save_invoice


INVOICE_TEXT = """Acme Office Supply
Invoice Number: AC-2048
Invoice Date: 2026-12-01
Due Date: 2026-12-31
PO Number: PO-883
Product Description: Printer paper
Quantity: 4
Unit Price: $12.50
Tax: $5.00
Total Amount: $55.00
Payment Terms: Net 30
"""


class InvoicePipelineTests(unittest.TestCase):
    def test_extracts_labeled_invoice_fields_and_checks_total(self):
        fields = extract_invoice_fields(INVOICE_TEXT)

        self.assertEqual(fields["vendor_name"], "Acme Office Supply")
        self.assertEqual(fields["invoice_number"], "AC-2048")
        self.assertEqual(fields["product_description"], "Printer paper")
        self.assertFalse(invoice_total_mismatch(fields))

        fields["total_amount"] = "$60.00"
        self.assertTrue(invoice_total_mismatch(fields))

    def test_extracts_text_from_pdf(self):
        document = fitz.open()
        page = document.new_page()
        page.insert_text((72, 72), INVOICE_TEXT)
        pdf_bytes = document.tobytes()
        document.close()

        progress = []
        text, method = extract_invoice_text(
            pdf_bytes,
            "invoice.pdf",
            lambda value, message: progress.append((value, message)),
        )

        self.assertIn("AC-2048", text)
        self.assertEqual(method, "PDF text extraction")
        self.assertEqual(progress[-1][0], 1.0)

    def test_saves_and_loads_invoice_history(self):
        fields = extract_invoice_fields(INVOICE_TEXT)
        with tempfile.TemporaryDirectory() as directory:
            database_path = Path(directory) / "invoices.sqlite3"

            invoice_id = save_invoice("invoice.pdf", fields, database_path)
            history = load_invoice_history(database_path=database_path)

        self.assertEqual(invoice_id, 1)
        self.assertEqual(history[0]["invoice_number"], "AC-2048")
        self.assertEqual(history[0]["filename"], "invoice.pdf")


if __name__ == "__main__":
    unittest.main()
