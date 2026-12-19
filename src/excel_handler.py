from openpyxl import Workbook

def save_contacts_to_excel(emails, phones, file_path):
    try:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Contacts"
        sheet.append(["Contact Type", "Contact Information"])
        for email in emails:
            sheet.append(["Email", email])
        for phone in phones:
            sheet.append(["Phone", phone])
        workbook.save(file_path)
        return True
    except Exception as error:
        print(f"Error saving Excel file: {error}")
        return False
