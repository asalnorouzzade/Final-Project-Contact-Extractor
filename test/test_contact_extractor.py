import os
import tempfile
import unittest
from openpyxl import load_workbook
from src.contact_extractor import extract_emails
from src.contact_extractor import extract_phones
from src.file_handler import read_file
from src.file_handler import remove_contacts_from_file
from src.excel_handler import save_contacts_to_excel

class TestContactExtractor(unittest.TestCase):
    def test_extract_valid_emails(self):
        text = "Contact us at info@example.com and test@gmail.com"
        result = extract_emails(text)
        self.assertEqual(
            result,
            ["info@example.com", "test@gmail.com"]
        )
    def test_extract_invalid_emails(self):
        text = "Invalid emails: ali@@test, user@.com"
        result = extract_emails(text)
        self.assertEqual(result, [])
    def test_extract_valid_phones(self):
        text = """
        021-12345678
        +989123456789
        09123456789
        (021) 12345678
        """
        result = extract_phones(text)
        self.assertEqual(
            result,
            [
                "021-12345678",
                "+989123456789",
                "09123456789",
                "(021) 12345678"
            ]
        )
    def test_extract_invalid_phones(self):
        text = "Invalid phone number: 0912345"
        result = extract_phones(text)
        self.assertEqual(result, [])
    def test_empty_file(self):
        content = ""
        emails = extract_emails(content)
        phones = extract_phones(content)
        self.assertEqual(emails, [])
        self.assertEqual(phones, [])
    def test_file_without_contacts(self):
        content = "Welcome to our company."
        emails = extract_emails(content)
        phones = extract_phones(content)
        self.assertEqual(emails, [])
        self.assertEqual(phones, [])
    def test_file_not_found(self):
        result = read_file("non_existing_file.txt")
        self.assertIsNone(result)
    def test_save_contacts_to_excel(self):
        emails = ["info@example.com", "test@gmail.com"]
        phones = ["09123456789", "021-12345678"]
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "contacts.xlsx")
            result = save_contacts_to_excel(
                emails,
                phones,
                file_path
            )
            self.assertTrue(result)
            workbook = load_workbook(file_path)
            sheet = workbook.active
            self.assertEqual(sheet["A1"].value, "Contact Type")
            self.assertEqual(sheet["B1"].value, "Contact Information")
            self.assertEqual(sheet["A2"].value, "Email")
            self.assertEqual(sheet["B2"].value, "info@example.com")
            self.assertEqual(sheet["A4"].value, "Phone")
            self.assertEqual(sheet["B4"].value, "09123456789")
            workbook.close()
    def test_remove_contacts_from_file(self):
        original_text = (
            "Contact: info@example.com\n"
            "Phone: 09123456789\n"
            "Company: Sepehr Tech"
        )
        emails = ["info@example.com"]
        phones = ["09123456789"]
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "contacts.txt")
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(original_text)
            result = remove_contacts_from_file(
                file_path,
                emails,
                phones
            )
            self.assertTrue(result)
            with open(file_path, "r", encoding="utf-8") as file:
                updated_text = file.read()
            self.assertNotIn("info@example.com", updated_text)
            self.assertNotIn("09123456789", updated_text)
            self.assertIn("Company: Sepehr Tech", updated_text)

if __name__ == "__main__":
    unittest.main()
