def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print("Error: The file was not found.")
    except PermissionError:
        print("Error: You do not have permission to open this file.")
    except OSError:
        print("Error: The file could not be opened.")
    return None

def remove_contacts_from_file(file_path, emails, phones):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        for contact in emails + phones:
            content = content.replace(contact, "")
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)
        return True
    except (OSError, UnicodeError) as error:
        print(f"Error updating the file: {error}")
        return False
