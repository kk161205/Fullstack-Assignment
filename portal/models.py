from django.db import models
from django.contrib.auth.models import User

class ExamForm(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    course = models.CharField(max_length=100)
    year = models.CharField(max_length=20)
    address = models.TextField()
    phone_number = models.CharField(max_length=20)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
