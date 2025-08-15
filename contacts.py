import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    """Load contacts from file or return empty dict"""
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_contacts(contacts):
    """Save contacts to file"""
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=2)

def add_contact(name, phone, email):
    """Add a new contact"""
    contacts = load_contacts()
    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"✅ Added {name}")

def list_contacts():
    """List all contacts"""
    contacts = load_contacts()
    for name, info in contacts.items():
        print(f"{name}: {info['phone']} | {info['email']}")