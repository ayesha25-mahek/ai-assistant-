from celery import shared_task
from django.contrib.auth.models import User
from .models import Reminder
import requests  # Webhook or browser notify

@shared_task
def check_reminders():
    now = datetime.now()
    due = Reminder.objects.filter(remind_time__lte=now, notified=False)
    for r in due:
        # Browser notification (or email/WhatsApp later)
        print(f"🚨 REMINDER: {r.text}")  # Terminal for now
        r.notified = True
        r.save()
