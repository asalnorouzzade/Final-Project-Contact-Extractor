import re

def extract_emails(text):
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    emails = re.findall(email_pattern, text)
    return emails

def extract_phones(text):
    phone_pattern = r'(?<!\d)(?:\+98\d{10}|09\d{9}|0\d{2}-\d{8}|\(0\d{2}\)\s?\d{8})(?!\d)'
    phones = re.findall(phone_pattern, text)
    return phones
