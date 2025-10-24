import os
import pandas as pd
import pywhatkit as kit
import time
import random
import tkinter as tk
from tkinter import filedialog, messagebox
from threading import Thread

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'xls', 'xlsx', 'csv'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if the uploaded file is an allowed type (Excel or CSV)."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def send_message(phone, message, image_path=None):
    """Send a WhatsApp message, optionally with an image, to the specified phone number."""
    try:
        delay_time = [10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]
        delay = random.choice(delay_time)
        time.sleep(delay)
        
        if image_path and isinstance(image_path, str) and image_path.strip():
            print(f"Sending image to {phone}...")
            kit.sendwhats_image(phone_no=phone, img_path=image_path, caption=message)
        else:
            print(f"Sending text message to {phone}...")
            kit.sendwhatmsg_instantly(phone_no=phone, message=message)
        
        time.sleep(10) 
        print(f"Message successfully sent to {phone}")
    except Exception as e:
        print(f"Failed to send message to {phone}: {str(e)}")

def send_whatsapp_messages(file_path):
    """Read the contact file and send WhatsApp messages to each contact."""
    print("Reading contacts from file...")
    try:
        contacts = pd.read_excel(file_path)
        # Display the columns found in the file for reference
        print("Columns found in the file:", contacts.columns.tolist())
        
        # Check for required columns
        phone_column = next((col for col in contacts.columns if 'phone' in col.lower()), None)
        message_column = next((col for col in contacts.columns if 'message' in col.lower()), None)
        image_column = next((col for col in contacts.columns if 'image' in col.lower()), None)

        if not phone_column or not message_column:
            print("Error: Required columns 'Phone Number' or 'Message' not found.")
            print("Available columns:", contacts.columns.tolist())
            return

        # Iterate through the rows and send messages
        for index, row in contacts.iterrows():
            phone = row[phone_column]
            message = row[message_column]
            image_path = row[image_column] if image_column and pd.notna(row[image_column]) else None

            print(f"Scheduling message to {phone}...")
            Thread(target=send_message, args=(phone, message, image_path)).start()

    except Exception as e:
        print(f"Failed to read file: {e}")

def upload_file():
    """Handle file upload and start WhatsApp message sending process."""
    file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("Excel files", "*.xls;*.xlsx"), ("CSV files", "*.csv")])
    
    if file_path and allowed_file(file_path):
        print(f"File uploaded and saved at {file_path}")
        Thread(target=send_whatsapp_messages, args=(file_path,)).start()
        messagebox.showinfo("Success", "File uploaded successfully, messages are being sent.")
    else:
        messagebox.showerror("Error", "Invalid file type. Only .xls, .xlsx, and .csv are allowed.")

# Create the main application window
root = tk.Tk()
root.title("WhatsApp Message Sender")
root.geometry("300x150")

# Create and place the upload button
upload_button = tk.Button(root, text="Upload Contacts File", command=upload_file)
upload_button.pack(pady=20)

# Start the Tkinter event loop
root.mainloop()
