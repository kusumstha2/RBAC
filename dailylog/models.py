from django.db import models
from django.conf import settings
from django.utils import timezone
from common.services import calculate_hours_spent
from tasks.models import Task 
from userauth.models import *

class DailyLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="daily_logs")
    task = models.ForeignKey( Task,  on_delete=models.SET_NULL, null=True,blank=True,related_name="daily_logs" )
    description = models.TextField()
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def hours_spent(self):
        #Compute hours spent 
         return calculate_hours_spent(self.start_time, self.end_time)

    def __str__(self):
        task_title = self.task.title if self.task else "General Log"
        return f"{self.user.email} - {task_title}"