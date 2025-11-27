# Drink Water reminder
import time
from plyer import notification

while True:
    print("Please sip some water!")
    try:
        notification.notify(
            title="Radhe Radhe",
            message="Oh Meri Shree Krishn Manoharini.",
            app_name="Water Reminder",
            timeout=10
        )
        print("Notification sent!")
    except Exception as e:
        print(f"Notification failed: {e}")
    time.sleep(15)
