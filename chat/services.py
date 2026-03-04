import requests
import json
from datetime import datetime
from .models import Reminder

def chat_with_ai(message):
    # Ask Ollama AI
    resp = requests.post('http://localhost:11434/api/generate', json={
        'model': 'llama3.2:latest',
        'prompt': f"User: {message}\nIf reminder, extract TEXT and DATETIME (ISO format).\nFormat: REMINDER:{{text,datetime}} or ANSWER:text",
        'stream': False
    })

    ai_reply = resp.json()['response']

    # Check if AI returned a reminder
    if "REMINDER:" in ai_reply:
        data = json.loads(ai_reply.split("REMINDER:")[1])
        event_time = datetime.fromisoformat(data['datetime'])
        Reminder.objects.create(text=data['text'], event_time=event_time)
        return f"✅ Added reminder: {data['text']} at {event_time.strftime('%Y-%m-%d %H:%M')}"

    # If user asked for schedule
    if "schedule" in message.lower():
        upcoming = Reminder.objects.filter(completed=False).values_list('text', 'event_time')
        if upcoming:
            return "Your upcoming reminders:\n" + "\n".join([f"- {t[0]} at {t[1].strftime('%Y-%m-%d %H:%M')}" for t in upcoming])
        return "No upcoming reminders!"

    # Default: just return AI's normal answer
    return ai_reply