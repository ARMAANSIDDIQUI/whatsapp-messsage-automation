import os
import pandas as pd
import pywhatkit as kit
import time
import random
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from threading import Thread

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'xls', 'xlsx', 'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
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
    except Exception as e:
        print(f"Failed to read Excel file: {e}")
        return

    for index, row in contacts.iterrows():
        phone = row['Phone Number']
        message = row['Message']
        image_path = row['Image Location'] if 'Image Location' in row and pd.notna(row['Image Location']) else None

        print(f"Scheduling message to {phone}...")
        Thread(target=send_message, args=(phone, message, image_path)).start()

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    """Handle file upload and start WhatsApp message sending process."""
    if request.method == 'POST':
        if 'file' not in request.files:
            return jsonify({"error": "No file part"}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No selected file"}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            print(f"File uploaded and saved at {file_path}")

            Thread(target=send_whatsapp_messages, args=(file_path,)).start()
            return jsonify({"message": "File uploaded successfully, messages are being sent."}), 200
        else:
            return jsonify({"error": "Invalid file type. Only .xls, .xlsx, and .csv are allowed."}), 400
    return render_template('upload.html')

if __name__ == '__main__':
    app.run(debug=True )
