import pyperclip
import random
import string
import os
def generate_password(length=12):
    """Generate a random password of specified length."""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password
def save_password(service, username, password):
    """Save the password to a file."""
    with open('passwords.txt', 'a') as f:
        f.write(f"{service}:{username}:{password}\n")
def load_passwords():
    """Load passwords from the file."""
    passwords = {}
    if os.path.exists('passwords.txt'):
        with open('passwords.txt', 'r') as f:
            for line in f:
                service, username, password = line.strip().split(':')
                passwords[service] = (username, password)
    return passwords
def main():
    while True:
        print("1. Generate a new password")
        print("2. View saved passwords")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            service = input("Enter the service name: ")
            username = input("Enter the username: ")
            password = generate_password()
            save_password(service, username, password)
            pyperclip.copy(password)
            print(f"Generated password for {service} has been copied to clipboard.")
        elif choice == '2':
            passwords = load_passwords()
            for service, (username, password) in passwords.items():
                print(f"Service: {service}, Username: {username}, Password: {password}")
        elif choice == '3':
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
    