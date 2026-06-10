import random
import time
from datetime import datetime
import csv

# Configuration Constants
BIN_HEIGHT = 30  # Total height of the waste bin in cm


def get_status(fill):
    """Classifies the bin fill level into professional smart-system categories."""
    if fill < 30:
        return "EMPTY"
    elif fill < 60:
        return "LOW"
    elif fill < 80:
        return "MEDIUM"
    elif fill < 95:
        return "HIGH"
    else:
        return "FULL"


print("Smart Waste Management System Simulator Running...")

# Fix: Added encoding="utf-8" so Windows can seamlessly save emojis inside the CSV file!
with open("data/bin_log.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    while True:
        # Simulate a distance sensor reading (1cm to 30cm)
        distance = random.randint(1, 30)

        # Calculate fill percentage based on sensor distance
        fill_percentage = ((BIN_HEIGHT - distance) / BIN_HEIGHT) * 100

        # Get our smart status classification
        status = get_status(fill_percentage)

        # Generate the current exact timestamp
        timestamp = datetime.now()

        # --- PHASE 10: Notification System Logic ---
        alert_msg = "No Alert"
        if fill_percentage >= 90:
            alert_msg = "🚨 CRITICAL ALERT!"
        elif fill_percentage >= 80:
            alert_msg = "⚠️ WARNING"

        # Print to terminal screen including our new alert messaging
        print(f"{timestamp} | Fill: {round(fill_percentage, 2)}% | Status: {status} | Alert: {alert_msg}")

        # Save historical log row to our CSV database file (including alert message)
        writer.writerow([timestamp, distance, round(fill_percentage, 2), status, alert_msg])
        file.flush()  # Instantly saves data to the file

        # Wait 3 seconds before taking the next sensor reading
        time.sleep(3)