import tkinter as tk
from tkinter import messagebox, filedialog
import csv
import os

class ContactForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Form")
        self.root.geometry("500x400")
        self.root.configure(bg="#f0f0f0")

        # Create CSV file if it doesn't exist
        self.csv_file = "contacts.csv"
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Full Name", "Email Address", "Phone Number", "Address"])

        # Create menu bar
        self.menu_bar = tk.Menu(root)
        self.root.config(menu=self.menu_bar)

        # File menu
        self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.file_menu.add_command(label="View Contacts", command=self.view_contacts)
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Exit", command=root.quit)
        self.menu_bar.add_cascade(label="File", menu=self.file_menu)

        # Form frame
        self.form_frame = tk.LabelFrame(root, text="Contact Details", padx=10, pady=10, bg="#f0f0f0")
        self.form_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Labels and Entry fields
        self.labels = ["Full Name:", "Email Address:", "Phone Number:", "Address:"]
        self.entries = {}

        for i, label_text in enumerate(self.labels):
            label = tk.Label(self.form_frame, text=label_text, bg="#f0f0f0")
            label.grid(row=i, column=0, sticky="w", pady=5)

            entry = tk.Entry(self.form_frame, width=40)
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label_text[:-1].lower()] = entry

        # Buttons
        self.button_frame = tk.Frame(self.form_frame, bg="#f0f0f0")
        self.button_frame.grid(row=len(self.labels), column=0, columnspan=2, pady=10)

        self.submit_btn = tk.Button(self.button_frame, text="Submit", command=self.submit_form, bg="#4CAF50", fg="white")
        self.submit_btn.pack(side="left", padx=5)

        self.clear_btn = tk.Button(self.button_frame, text="Clear", command=self.clear_form, bg="#f44336", fg="white")
        self.clear_btn.pack(side="left", padx=5)

    def submit_form(self):
        # Get all values
        data = {field: entry.get().strip() for field, entry in self.entries.items()}

        # Validate fields
        for field, value in data.items():
            if not value:
                messagebox.showerror("Error", f"Please fill in the {field} field")
                return

        # Save to CSV
        try:
            with open(self.csv_file, mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([data['full name'], data['email address'], 
                               data['phone number'], data['address']])
            messagebox.showinfo("Success", "Contact saved successfully!")
            self.clear_form()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save contact: {str(e)}")

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

    def view_contacts(self):
        try:
            os.startfile(self.csv_file)  # For Windows
            # For Mac/Linux, you might need: os.system(f'open {self.csv_file}')
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactForm(root)
    root.mainloop()