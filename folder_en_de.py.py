import os
import customtkinter as ctk
from tkinter import filedialog
from cryptography.fernet import Fernet
import base64
import hashlib

class FolderEncryptorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔒 Folder Encryption & Decryption Tool")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        ctk.set_appearance_mode("light")  # or "dark"
        ctk.set_default_color_theme("blue")  # blue, green, dark-blue

        self.folder_path = ""
        
        # UI Elements
        self.title_label = ctk.CTkLabel(root, text="📂 Secure Your Folder", font=("Arial", 28, "bold"))
        self.title_label.pack(pady=20)

        self.select_button = ctk.CTkButton(root, text="Select Folder", command=self.select_folder, width=300, height=40)
        self.select_button.pack(pady=10)

        self.password_entry = ctk.CTkEntry(root, width=300, placeholder_text="Enter Password")
        self.password_entry.pack(pady=10)

        self.encrypt_button = ctk.CTkButton(root, text="Encrypt Folder", command=self.encrypt_folder, width=300, height=40)
        self.encrypt_button.pack(pady=10)

        self.decrypt_button = ctk.CTkButton(root, text="Decrypt Folder", command=self.decrypt_folder, width=300, height=40)
        self.decrypt_button.pack(pady=10)

        self.status_label = ctk.CTkLabel(root, text="", font=("Arial", 16))
        self.status_label.pack(pady=20)

    def select_folder(self):
        self.folder_path = filedialog.askdirectory()
        if self.folder_path:
            self.status_label.configure(text=f"Selected Folder: {os.path.basename(self.folder_path)} ✅")

    def generate_key(self, password):
        # Derive a key from the password using SHA256 and base64
        password_bytes = password.encode('utf-8')
        hashed_password = hashlib.sha256(password_bytes).digest()
        return base64.urlsafe_b64encode(hashed_password)

    def encrypt_file(self, file_path, fernet):
        try:
            with open(file_path, 'rb') as file:
                data = file.read()
            encrypted = fernet.encrypt(data)
            with open(file_path, 'wb') as file:
                file.write(encrypted)
        except Exception as e:
            print(f"Error encrypting {file_path}: {e}")

    def decrypt_file(self, file_path, fernet):
        try:
            with open(file_path, 'rb') as file:
                data = file.read()
            decrypted = fernet.decrypt(data)
            with open(file_path, 'wb') as file:
                file.write(decrypted)
        except Exception as e:
            print(f"Error decrypting {file_path}: {e}")

    def encrypt_folder(self):
        password = self.password_entry.get()
        if not self.folder_path or not password:
            self.status_label.configure(text="❗ Please select a folder and enter a password.")
            return

        fernet = Fernet(self.generate_key(password))

        for root_dir, _, files in os.walk(self.folder_path):
            for file in files:
                file_path = os.path.join(root_dir, file)
                self.encrypt_file(file_path, fernet)

        self.status_label.configure(text="🔒 Folder Encrypted Successfully!")

    def decrypt_folder(self):
        password = self.password_entry.get()
        if not self.folder_path or not password:
            self.status_label.configure(text="❗ Please select a folder and enter a password.")
            return

        fernet = Fernet(self.generate_key(password))

        try:
            for root_dir, _, files in os.walk(self.folder_path):
                for file in files:
                    file_path = os.path.join(root_dir, file)
                    self.decrypt_file(file_path, fernet)

            self.status_label.configure(text="🔓 Folder Decrypted Successfully!")
        except Exception as e:
            self.status_label.configure(text=f"Error: {e}")

def main():
    root = ctk.CTk()
    app = FolderEncryptorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
