This project was developed as the final project of the AIM Academy Summer Bootcamp, instructed by [Daniyal Iranmehr](https://github.com/Daniyaliranmehr). It was completed individually by [Asal Norouzzade](https://github.com/asalnorouzzade).

# Final Project-Contact Extractor
This is my Python project. It reads a txt file and finds email addresses and phone numbers in it. At the end, it shows how many emails and phone numbers were found and lists them in a simple report.

## Installation
I used Python's built-in libraries in this project, so I don't need to install any extra packages. I just need to have Python installed on my system.

## How to Run
To run my project:
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run this command:
```bash
python src/main.py
```
4. When the program asks for the file path, enter your txt file path.
For example:
```text
input/contacts.txt
```

## Project Structure
My project has the following folders and files:
```text
Final Project-Contact Extractor/
│
├── input/
│   └── contacts.txt
│
├── src/
│   ├── contact_extractor.py
│   ├── file_handler.py
│   ├── main.py
│   └── report.py
│
├── test/
│   └── test_contact_extractor.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Features
- Reads a txt file.
- Finds and counts emails and phone numbers in the text.
- Shows results in a simple report.
- Shows an error message if the file does not exist.

## Sample Input
Example of the text file (`contacts.txt`):
```text
Welcome to Sepehr Tech Company
Founded in 2015, Tehran, Iran

General inquiries: info@sepehrtech.com
Phone: 021-88123456

Sales Department
Manager: Ali Rezaei
Email: ali.rezaei@sepehrtech.co.ir
Mobile: 09123456789

Support Team
Email: support@sepehrtech.com
Hotline: (021) 77654321
Mobile: +989351234567

Our office is open from Saturday to Wednesday, 8:00 to 16:00.
Invalid examples that must NOT be extracted: ali@@test, user@.com, 0912345
```

## Sample Output
```text
===== Contact Report =====

Emails found: 3
  1. info@sepehrtech.com
  2. ali.rezaei@sepehrtech.co.ir
  3. support@sepehrtech.com

Phone numbers found: 4
  1. 021-88123456
  2. 09123456789
  3. (021) 77654321
  4. +989351234567
```

## Testing
I used Python's unittest to test my project and make sure it works correctly.
To run the tests, use this command:
```bash
python -m unittest discover -s test -v
```
I tested:
- Valid and invalid emails and phone numbers.
- Empty files.
- Files that do not exist.

## Team Members
- Asal Norouzzade-Individual Project
