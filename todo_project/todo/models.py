from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone 

class Todo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)       # Task title
    description = models.TextField(blank=True, null=True)  # Task description
    completed = models.BooleanField(default=False)   # Task completion status
    created_at = models.DateTimeField(default=timezone.now)  # Optional: track creation time


    def __str__(self):
        return self.subject
	
