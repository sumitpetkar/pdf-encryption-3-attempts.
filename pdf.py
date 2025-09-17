import os
import sys
import json
from pathlib import Path
from getpass import getpass

# Configurable variables
PDF_FILE = "protected.pdf"  # Your encrypted PDF file
PDF_PASSWORD = "YourStrongPassword"  # Set your desired PDF password
ATTEMPT_FILE = Path.home() / ".pdf_access_attempts.json"
MAX_ATTEMPTS = 3

def load_attempts():
    if not ATTEMPT_FILE.exists():
        return {"attempts": 0, "locked": False}
    with open(ATTEMPT_FILE, "r") as f:
        return json.load(f)

def save_attempts(data):
    with open(ATTEMPT_FILE, "w") as f:
        json.dump(data, f)

def open_pdf():
    os.system(f'start "" "{PDF_FILE}"')  # Windows system command to open the PDF

def main():
    attempts_data = load_attempts()

    if attempts_data.get("locked"):
        print("\n🚫 The PDF is permanently locked after 3 incorrect attempts.\n")
        input("Press Enter to exit...")
        sys.exit()

    while attempts_data["attempts"] < MAX_ATTEMPTS:
        print("\n🔒 Enter PDF Password:")
        user_pass = getpass("Password: ")

        if user_pass == PDF_PASSWORD:
            print("\n✅ Access granted! Opening PDF...\n")
            open_pdf()
            # Reset attempts after successful access
            save_attempts({"attempts": 0, "locked": False})
            input("Press Enter to exit...")
            sys.exit()
        else:
            print("\n❌ Incorrect password.")
            attempts_data["attempts"] += 1

            if attempts_data["attempts"] >= MAX_ATTEMPTS:
                print("\n⚠️ The PDF is now permanently locked.")
                attempts_data["locked"] = True
                save_attempts(attempts_data)
                input("Press Enter to exit...")
                sys.exit()
            else:
                print(f"Attempts remaining: {MAX_ATTEMPTS - attempts_data['attempts']}")
                save_attempts(attempts_data)

    print("\n🚫 No attempts left. Exiting...")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
