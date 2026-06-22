import re
import os
from collections import Counter

# --------------------
# Input File Validation
# --------------------

while True:
    input_file = input("Enter txt file name: ")

    if not os.path.isfile(input_file):
        print("File not found.")
        continue

    break

# --------------------
# Read File
# --------------------

try:
    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()
except Exception as e:
    print("Unable to read file:", e)
    exit()

# --------------------
# Email Extraction
# --------------------

all_candidates = re.findall(
    r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+',
    content
)

# FIXED: Added .lower() here to fix case-sensitivity duplicates!
all_candidates = [
    email.rstrip(".,;:!?").lower()
    for email in all_candidates
]

valid_emails = []
invalid_emails = []

for email in all_candidates:

    if re.fullmatch(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
        email
    ):
        valid_emails.append(email)
    else:
        invalid_emails.append(email)

# --------------------
# Duplicate Detection & Cleaning
# --------------------

overall_counter = Counter(all_candidates)

unique_valid = sorted(list(set(valid_emails)))
unique_invalid = sorted(list(set(invalid_emails)))

duplicates = {email: count for email, count in overall_counter.items() if count > 1}
duplicate_count = sum(count - 1 for count in duplicates.values())

# --------------------
# Output Choice
# --------------------

while True:
    choice = input("\n1. Create New File\n2. Rewrite Existing File\nChoose: ")

    if choice == "1":
        output_file = input("Enter new output file name: ")
        if not output_file.endswith(".txt"):
            output_file += ".txt"
            
        if os.path.exists(output_file):
            permission = input("File already exists. Overwrite? (y/n): ")
            if permission.lower() != "y":
                continue
        break

    elif choice == "2":
        output_file = input("Enter file to rewrite: ")
        
        # FIXED: Automatically add .txt so the rewrite option works!
        if not output_file.endswith(".txt"):
            output_file += ".txt"

        if not os.path.exists(output_file):
            print("File does not exist.")
            continue

        permission = input("Rewrite this file? (y/n): ")
        if permission.lower() == "y":
            break
    else:
        print("Invalid choice. Enter 1 or 2.")

# --------------------
# Save Results
# --------------------

with open(output_file, "w", encoding="utf-8") as file:
    if not all_candidates:
        file.write("No emails found.\n")
        
    file.write("===== VALID EMAILS (UNIQUE) =====\n\n")
    if unique_valid:
        for email in unique_valid:
            file.write(email + "\n")
    else:
        file.write("None\n")

    file.write("\n\n===== INVALID EMAILS (UNIQUE) =====\n\n")
    if unique_invalid:
        for email in unique_invalid:
            file.write(email + "\n")
    else:
        file.write("None\n")

    file.write("\n\n===== DUPLICATES =====\n\n")
    if duplicates:
        for email, count in duplicates.items():
            file.write(f"{email} -> appears {count} times\n")
    else:
        file.write("No duplicates found.\n")

    file.write("\n\n===== SUMMARY =====\n\n")
    file.write(f"Total Emails Found : {len(all_candidates)}\n")
    file.write(f"Unique Emails      : {len(overall_counter)}\n")
    file.write(f"Valid Emails       : {len(valid_emails)}\n")
    file.write(f"Invalid Emails     : {len(invalid_emails)}\n")
    file.write(f"Duplicate Emails   : {duplicate_count}\n")

print(f"\nReport successfully saved to {output_file}.")