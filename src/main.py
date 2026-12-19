from file_handler import read_file, remove_contacts_from_file
from contact_extractor import extract_emails, extract_phones
from report import display_report
from excel_handler import save_contacts_to_excel

def main():
    file_path = input("Enter the TXT file path: ")
    content = read_file(file_path)
    if content is None:
        return
    emails = extract_emails(content)
    phones = extract_phones(content)
    excel_saved = save_contacts_to_excel(
        emails,
        phones,
        "output/contacts.xlsx"
    )
    if excel_saved:
        print("Contacts were saved to Excel successfully.")
        file_updated = remove_contacts_from_file(
            file_path,
            emails,
            phones
        )
        if file_updated:
            print("Contacts were removed from the TXT file successfully.")
        else:
            print("Failed to remove contacts from the TXT file.")
    else:
        print("Failed to save contacts to Excel.")
    display_report(emails, phones)

if __name__ == "__main__":
    main()
