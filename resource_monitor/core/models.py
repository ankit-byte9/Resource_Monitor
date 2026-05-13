from django.db import models
from django.contrib.auth.models import User

class Resource(models.Model):
    STATUS_CHOICES = [
        ('Healthy', 'Healthy'),
        ('Warning', 'Warning'),
        ('Critical', 'Critical'),
    ]

    name = models.CharField(max_length=100)
    resource_type = models.CharField(max_length=50)
    usage_percent = models.FloatField(default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Healthy')
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"