# reminder_checker.py
import schedule
import time
from datetime import datetime
import os
import django

# Setup Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "assistant.settings")
django.setup()

from chat.models import Reminder

def check_reminders():
    now = datetime.now()
    reminders = Reminder.objects.filter(remind_time__lte=now, notified=False)
    for r in reminders:
        # Here you can send WhatsApp/email notifications
        print(f"Reminder: {r.text} at {r.remind_time}")
        r.notified = True
        r.save()

# Schedule every minute
schedule.every(1).minute.do(check_reminders)

while True:
    schedule.run_pending()
    time.sleep(10)