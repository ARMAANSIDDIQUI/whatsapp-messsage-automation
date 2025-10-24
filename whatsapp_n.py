import pywhatkit as kit
import time

phone_number = "+917983571338"
base_message = "Mere 10,000 kab lautayega? Mai uthwa lunga nhi diye  2 din ke andar to! "
n = 10000

for i in range(1, n + 1):
    message = f"{base_message} #{i}"
    try:
        print(f"Sending to {phone_number}: {message}")
        kit.sendwhatmsg_instantly(phone_no=phone_number, message=message, wait_time=15, tab_close=True)
        time.sleep(6)
    except Exception as e:
        print(f"Failed to send message #{i} to {phone_number}: {e}")
