import pywhatkit as kit
import pandas as pd
import time
from pathlib import Path

# =========================
# CONFIGURATION
# =========================

EXCEL_PATH = "contacts.xlsx"
IMAGE_FOLDER = "flyers"
IMAGE_NAME = "Happy_New_Year_Flyer.jpg" # change flyer here
MESSAGE_TEMPLATE_PATH = "templates\seminar.txt"

SEND_DELAY_SECONDS = 20  # safeguard delay between messages

# =========================
# LOAD DATA
# =========================

contacts = pd.read_excel(EXCEL_PATH)

with open(MESSAGE_TEMPLATE_PATH, "r", encoding="utf-8") as file:
    template = file.read()

image_path = Path(IMAGE_FOLDER) / IMAGE_NAME

# =========================
# SEND WHATSAPP MESSAGES
# =========================

for index, row in contacts.iterrows():
    name = row["name"]
    phone = str(row["phone"])

    personalized_message = template.format(name=name)

    try:
        print(f"Sending message to {name} ({phone})...")

        kit.sendwhats_image(
            receiver=f"+{phone}",
            img_path=str(image_path),
            caption=personalized_message,
            wait_time=15,       # time for WhatsApp Web to load
            tab_close=True,
            close_time=3
        )

        time.sleep(SEND_DELAY_SECONDS)

    except Exception as e:
        print(f"Failed to send to {name}: {e}")

print("✅ All messages processed.")
