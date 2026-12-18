import unittest
from src.contact_extractor import extract_emails
from src.contact_extractor import extract_phones
from src.file_handler import read_file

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

if __name__ == "__main__":
    unittest.main()
