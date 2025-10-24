import pandas as pd
import pywhatkit as kit
import time
import re

file_path = "C:/Users/dell/Downloads/farewell_message_list.xlsx"
data = pd.read_excel(file_path)
data.columns = data.columns.str.strip()
message = """ """

for index, row in data.iterrows():
    raw_number = str(row['Number']).strip().replace(" ", "").replace("-", "")
    if raw_number.startswith('+'):
        raw_number = raw_number[1:]
    if raw_number.startswith('91') and len(raw_number) == 12:
        number = '+' + raw_number
    elif len(raw_number) == 10 and raw_number.isdigit():
        number = '+91' + raw_number
    else:
        print(f"Skipping invalid number: {row['Number']}")
        continue
    try:
        print(f"Sending to {number}: {message}")
        kit.sendwhatmsg_instantly(phone_no=number, message=message, wait_time=15, tab_close=True)
        time.sleep(13)
    except Exception as e:
        print(f"Failed to send to {number}: {e}")