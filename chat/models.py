from django.db import models
from datetime import timedelta

class Reminder(models.Model):
    text = models.TextField()
    event_time = models.DateTimeField()
    completed = models.BooleanField(default=False)
    remind_time = models.DateTimeField(null=True, blank=True)
    notified = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.remind_time:
            self.remind_time = self.event_time - timedelta(minutes=10)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.text} at {self.event_time}"